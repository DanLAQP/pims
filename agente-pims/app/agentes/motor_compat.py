"""Motor agéntico para proveedores con API compatible con OpenAI (Chat Completions):
Google Gemini (plan gratuito), Groq, OpenRouter u Ollama local.

Mismo contrato que `motor.Agente` (Claude): mismas herramientas, misma traza, mismas validaciones.
Solo cambia el formato de los mensajes y de las llamadas a herramientas.
"""
import copy
import json
import logging
import time
from types import SimpleNamespace

import openai
from flask import current_app

from .motor import Agente, AgenteDetenido, Contexto, Herramienta, registrar_traza

log = logging.getLogger(__name__)

PROVEEDORES = {
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
               "clave": "GEMINI_API_KEY", "modelo": "GEMINI_MODEL"},
    "openai_compat": {"base_url": None, "clave": "LLM_API_KEY", "modelo": "LLM_MODEL"},
}


def _sanear_esquema(esquema: dict) -> dict:
    """Gemini acepta un subconjunto de JSON Schema: sin listas de tipos (["integer","null"]).
    Un campo anulable pasa a tipo simple y deja de ser obligatorio (el código trata 0/ausente como null)."""
    esquema = copy.deepcopy(esquema)

    def visitar(nodo):
        if not isinstance(nodo, dict):
            return
        props = nodo.get("properties", {})
        anulables = set()
        for nombre, p in props.items():
            if isinstance(p.get("type"), list):
                tipos = [t for t in p["type"] if t != "null"]
                p["type"] = tipos[0] if tipos else "string"
                anulables.add(nombre)
            visitar(p)
        if "required" in nodo:
            nodo["required"] = [r for r in nodo["required"] if r not in anulables]
        if "items" in nodo:
            visitar(nodo["items"])

    visitar(esquema)
    return esquema


class AgenteCompatOpenAI(Agente):
    def __init__(self, nombre: str, system_prompt: str, herramientas: list[Herramienta]):
        cfg = current_app.config
        self.nombre = nombre
        self.system_prompt = system_prompt
        self.herramientas = {h.nombre: h for h in herramientas}
        self.max_turnos = cfg["AGENT_MAX_TURNS"]
        self.esfuerzo = cfg["LLM_REASONING_EFFORT"]
        self.intervalo = cfg["LLM_MIN_INTERVAL"]
        self._ultima = 0.0
        self.tokens = {"entrada": 0, "salida": 0}

        prov = PROVEEDORES[cfg["LLM_PROVIDER"]]
        clave = cfg.get(prov["clave"])
        if not clave and cfg["LLM_PROVIDER"] == "gemini":
            raise AgenteDetenido("Falta GEMINI_API_KEY en el archivo .env (obténgala en aistudio.google.com).")
        self.modelo = cfg[prov["modelo"]]
        self.cliente = openai.OpenAI(api_key=clave or "sin-clave",
                                     base_url=prov["base_url"] or cfg["LLM_BASE_URL"], max_retries=3)
        self.mensajes = [{"role": "system", "content": system_prompt}]
        self.definiciones = []
        for h in self.herramientas.values():
            fn = {"name": h.nombre, "description": h.descripcion}
            if h.esquema.get("properties"):  # Gemini rechaza objetos sin propiedades
                fn["parameters"] = _sanear_esquema(h.esquema)
            self.definiciones.append({"type": "function", "function": fn})

    def _llamar_modelo(self):
        # Respeta el límite de solicitudes por minuto del plan gratuito
        espera = self.intervalo - (time.monotonic() - self._ultima)
        if espera > 0:
            time.sleep(espera)
        params = dict(model=self.modelo, messages=self.mensajes, tools=self.definiciones, tool_choice="auto")
        if self.esfuerzo:
            params["reasoning_effort"] = self.esfuerzo
        for intento in range(5):
            try:
                self._ultima = time.monotonic()
                return self.cliente.chat.completions.create(**params)
            except (openai.RateLimitError, openai.InternalServerError) as e:
                # 429 = cuota del plan gratuito; 5xx/503 = modelo saturado. Ambos suelen ser temporales.
                if intento == 4:
                    motivo = ("Cuota del plan gratuito agotada (429). Espere unos minutos o hasta el día siguiente"
                              if isinstance(e, openai.RateLimitError) else
                              f"El modelo {self.modelo} está saturado (5xx). Pruebe otro GEMINI_MODEL o más tarde")
                    raise AgenteDetenido(f"{motivo}. Detalle: {e}") from e
                pausa = 30 * (intento + 1)
                log.warning("%s del proveedor; reintento en %ss", type(e).__name__, pausa)
                time.sleep(pausa)
            except openai.AuthenticationError as e:
                raise AgenteDetenido(f"API key inválida para {current_app.config['LLM_PROVIDER']}: {e}") from e
            except openai.APIStatusError as e:
                raise AgenteDetenido(f"Error del proveedor ({e.status_code}): {e.message}") from e
            except openai.APIConnectionError as e:
                raise AgenteDetenido(f"No se pudo conectar con el proveedor: {e}") from e

    def ejecutar(self, ctx: Contexto, mensaje: str) -> str:
        self.mensajes.append({"role": "user", "content": mensaje})
        registrar_traza(ctx.evaluacion_id, self.nombre, "inicio", "mensaje", mensaje, "")
        texto_final = ""
        for _ in range(self.max_turnos):
            resp = self._llamar_modelo()
            if resp.usage:
                self._contabilizar_tokens(ctx.evaluacion_id, resp.usage.prompt_tokens or 0,
                                          resp.usage.completion_tokens or 0, self)
            if not resp.choices:
                raise AgenteDetenido("El proveedor devolvió una respuesta vacía.")
            eleccion = resp.choices[0]
            msg = eleccion.message
            # Se conserva el mensaje completo (incluye la "thought signature" de Gemini en las tool_calls)
            asistente = msg.model_dump(exclude_none=True)
            asistente["role"] = "assistant"
            self.mensajes.append(asistente)

            texto = (msg.content or "").strip()
            llamadas = msg.tool_calls or []
            registrar_traza(ctx.evaluacion_id, self.nombre, "modelo", eleccion.finish_reason or "",
                            {"herramientas": [c.function.name for c in llamadas]}, texto)
            if texto:
                texto_final = texto

            if not llamadas:
                if eleccion.finish_reason == "length":
                    self.mensajes.append({"role": "user", "content": "Continúa donde te quedaste."})
                    continue
                if eleccion.finish_reason == "content_filter":
                    raise AgenteDetenido("El proveedor bloqueó la respuesta por su filtro de contenido.")
                return texto_final

            for c in llamadas:
                try:
                    entrada = json.loads(c.function.arguments or "{}")
                    uso = SimpleNamespace(id=c.id, name=c.function.name, input=entrada)
                    resultado = self._ejecutar_herramienta(ctx, uso)
                    contenido = resultado["content"]
                except json.JSONDecodeError:
                    contenido = "Error: los argumentos no son JSON válido. Reintente la llamada."
                    registrar_traza(ctx.evaluacion_id, self.nombre, "herramienta", c.function.name,
                                    c.function.arguments, contenido)
                self.mensajes.append({"role": "tool", "tool_call_id": c.id, "content": contenido})

        raise AgenteDetenido(f"El agente {self.nombre} superó el máximo de {self.max_turnos} turnos.")


def crear_agente(nombre: str, system_prompt: str, herramientas: list[Herramienta], max_turnos: int | None = None) -> Agente:
    """Fábrica: elige el motor según LLM_PROVIDER (gemini | anthropic | openai_compat)."""
    if current_app.config["LLM_PROVIDER"] == "anthropic":
        agente = Agente(nombre, system_prompt, herramientas)
    else:
        agente = AgenteCompatOpenAI(nombre, system_prompt, herramientas)
    if max_turnos:
        agente.max_turnos = max_turnos
    return agente
