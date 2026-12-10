"""Motor agéntico: bucle de uso de herramientas sobre la Messages API de Claude.

Se usa un bucle manual (en lugar del tool runner) para poder registrar en la base de datos cada
llamada al modelo y cada herramienta ejecutada: esa traza es la información documentada que
permite auditar qué hizo el agente y con qué datos (ISO/IEC 27001 cl. 7.5, ISO/IEC 27701 6.9.4.1).
"""
import json
import logging
from dataclasses import dataclass, field
from typing import Any, Callable

import anthropic
from flask import current_app

from ..extensions import db
from ..models import Evaluacion, TrazaAgente

log = logging.getLogger(__name__)
MAX_TRAZA = 4000


@dataclass
class Herramienta:
    nombre: str
    descripcion: str
    esquema: dict
    funcion: Callable[..., Any]

    def definicion(self) -> dict:
        return {"name": self.nombre, "description": self.descripcion, "input_schema": self.esquema}


@dataclass
class Contexto:
    evaluacion_id: int
    agente: str
    datos: dict = field(default_factory=dict)


class AgenteDetenido(Exception):
    pass


def registrar_traza(evaluacion_id, agente, tipo, nombre="", entrada="", salida=""):
    if evaluacion_id is None:  # el chat no pertenece a un ciclo: su traza va en MensajeChat.herramientas
        return

    def _txt(v):
        if not isinstance(v, str):
            v = json.dumps(v, ensure_ascii=False, default=str)
        return v[:MAX_TRAZA] + ("…" if len(v) > MAX_TRAZA else "")

    db.session.add(TrazaAgente(evaluacion_id=evaluacion_id, agente=agente, tipo=tipo, nombre=nombre,
                               entrada=_txt(entrada), salida=_txt(salida)))
    db.session.commit()


class Agente:
    def __init__(self, nombre: str, system_prompt: str, herramientas: list[Herramienta]):
        self.nombre = nombre
        self.system_prompt = system_prompt
        self.herramientas = {h.nombre: h for h in herramientas}
        self.mensajes: list[dict] = []
        cfg = current_app.config
        self.modelo = cfg["ANTHROPIC_MODEL"]
        self.esfuerzo = cfg["AGENT_EFFORT"]
        self.max_turnos = cfg["AGENT_MAX_TURNS"]
        self.fallbacks = cfg["AGENT_USE_FALLBACKS"]
        self.cliente = anthropic.Anthropic()
        self.tokens = {"entrada": 0, "salida": 0}

    # ------------------------------------------------------------ llamada al modelo
    def _llamar_modelo(self):
        params = dict(
            model=self.modelo,
            max_tokens=16000,
            # El system prompt (skill + referencias) es estable: se cachea entre turnos.
            system=[{"type": "text", "text": self.system_prompt, "cache_control": {"type": "ephemeral"}}],
            tools=[h.definicion() for h in self.herramientas.values()],
            messages=self.mensajes,
            thinking={"type": "adaptive"},
            output_config={"effort": self.esfuerzo},
        )
        if self.fallbacks:
            # Si el modelo declina por política, la API reintenta en un modelo de respaldo.
            return self.cliente.beta.messages.create(
                betas=["server-side-fallback-2026-07-01"], fallbacks="default", **params)
        return self.cliente.messages.create(**params)

    # ------------------------------------------------------------ bucle agéntico
    def ejecutar(self, ctx: Contexto, mensaje: str) -> str:
        """Agrega un mensaje de usuario y corre el bucle hasta que el agente deje de usar herramientas."""
        self.mensajes.append({"role": "user", "content": mensaje})
        registrar_traza(ctx.evaluacion_id, self.nombre, "inicio", "mensaje", mensaje, "")

        texto_final = ""
        for _ in range(self.max_turnos):
            try:
                resp = self._llamar_modelo()
            except anthropic.RateLimitError as e:
                raise AgenteDetenido(f"Límite de uso de la API alcanzado: {e}") from e
            except anthropic.APIStatusError as e:
                raise AgenteDetenido(f"Error de la API ({e.status_code}): {e.message}") from e
            except anthropic.APIConnectionError as e:
                raise AgenteDetenido(f"No se pudo conectar con la API: {e}") from e

            self._contabilizar(ctx.evaluacion_id, resp.usage, self)
            # Se devuelve el contenido completo (incluye bloques de pensamiento) sin modificar.
            self.mensajes.append({"role": "assistant", "content": resp.content})

            texto = "\n".join(b.text for b in resp.content if b.type == "text").strip()
            usos = [b for b in resp.content if b.type == "tool_use"]
            registrar_traza(ctx.evaluacion_id, self.nombre, "modelo", resp.stop_reason or "",
                            {"herramientas": [u.name for u in usos]}, texto)
            if texto:
                texto_final = texto

            if resp.stop_reason == "refusal":
                raise AgenteDetenido("El modelo declinó la solicitud (stop_reason=refusal).")
            if resp.stop_reason == "pause_turn":
                continue
            if not usos:
                if resp.stop_reason == "max_tokens":
                    self.mensajes.append({"role": "user", "content": "Continúa donde te quedaste."})
                    continue
                return texto_final

            resultados = [self._ejecutar_herramienta(ctx, u) for u in usos]
            # Todos los resultados en un único mensaje de usuario (uso paralelo de herramientas).
            self.mensajes.append({"role": "user", "content": resultados})

        raise AgenteDetenido(f"El agente {self.nombre} superó el máximo de {self.max_turnos} turnos.")

    def _ejecutar_herramienta(self, ctx: Contexto, uso) -> dict:
        herr = self.herramientas.get(uso.name)
        entrada = uso.input if isinstance(uso.input, dict) else {}
        try:
            if herr is None:
                raise ValueError(f"Herramienta desconocida: {uso.name}")
            salida = herr.funcion(ctx, **entrada)
            contenido = json.dumps(salida, ensure_ascii=False, default=str)
            es_error = isinstance(salida, dict) and salida.get("error") is True
        except TypeError as e:
            db.session.rollback()
            contenido, es_error = f"Parámetros inválidos para {uso.name}: {e}", True
        except Exception as e:  # el error vuelve al agente para que corrija
            db.session.rollback()
            log.exception("Fallo en herramienta %s", uso.name)
            contenido, es_error = f"Error ejecutando {uso.name}: {e}", True
        registrar_traza(ctx.evaluacion_id, self.nombre, "herramienta", uso.name, entrada, contenido)
        if isinstance(ctx.datos.get("registro"), list):
            ctx.datos["registro"].append({"nombre": uso.name, "entrada": entrada, "error": es_error,
                                          "resumen": contenido[:400]})
        return {"type": "tool_result", "tool_use_id": uso.id, "content": contenido, "is_error": es_error}

    @classmethod
    def _contabilizar(cls, evaluacion_id, usage, agente=None):
        if usage:
            entrada = (usage.input_tokens or 0) + (getattr(usage, "cache_read_input_tokens", 0) or 0) + (
                getattr(usage, "cache_creation_input_tokens", 0) or 0)
            cls._contabilizar_tokens(evaluacion_id, entrada, usage.output_tokens or 0, agente)

    @staticmethod
    def _contabilizar_tokens(evaluacion_id, entrada: int, salida: int, agente=None):
        if agente is not None and hasattr(agente, "tokens"):
            agente.tokens["entrada"] += entrada
            agente.tokens["salida"] += salida
        if evaluacion_id is None:
            return
        ev = db.session.get(Evaluacion, evaluacion_id)
        if ev:
            ev.tokens_entrada = (ev.tokens_entrada or 0) + entrada
            ev.tokens_salida = (ev.tokens_salida or 0) + salida
            db.session.commit()
