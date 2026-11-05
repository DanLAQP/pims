"""Prueba del motor compatible con OpenAI (Gemini) SIN llamar a la API.
Ejecutar:  python tests/test_gemini_offline.py
"""
import json
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

from app import create_app  # noqa: E402
from app.agentes import motor_compat  # noqa: E402
from app.agentes.herramientas import HERRAMIENTAS_EVALUADOR, HERRAMIENTAS_REMEDIADOR  # noqa: E402
from app.config import Config  # noqa: E402


class ConfigGemini(Config):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{tempfile.mkdtemp()}/gemini.db"
    LLM_PROVIDER = "gemini"
    GEMINI_API_KEY = "clave-falsa"
    LLM_MIN_INTERVAL = 0
    VALIDATION_RETRIES = 1


class Msg:
    def __init__(self, content=None, tool_calls=None):
        self.content, self.tool_calls = content, tool_calls

    def model_dump(self, exclude_none=True):
        d = {"role": "assistant", "content": self.content}
        if self.tool_calls:
            d["tool_calls"] = [{"id": c.id, "type": "function",
                                "function": {"name": c.function.name, "arguments": c.function.arguments},
                                "extra_content": {"google": {"thought_signature": "firma"}}}
                               for c in self.tool_calls]
        return {k: v for k, v in d.items() if v is not None}


def _llamada(nombre, args, n=[0]):
    n[0] += 1
    return NS(id=f"call_{n[0]}", function=NS(name=nombre, arguments=json.dumps(args)))


def _resp(llamadas=None, texto=None, fin="tool_calls"):
    return NS(choices=[NS(message=Msg(texto, llamadas), finish_reason=fin)],
              usage=NS(prompt_tokens=200, completion_tokens=40))


def guion_evaluador(org):
    from app import calculos
    items = []
    for cid, tid in calculos.casillas_esperadas(org):
        items.append(dict(control_id=cid, tratamiento_id=tid or 0, estado="P", evidencia="Declaración del usuario",
                          hallazgo="Existe pero sin documentar", impacto=2, probabilidad=2,
                          recomendacion="Documentar y aprobar el procedimiento correspondiente",
                          responsable="Oficial de datos personales"))
    yield _resp([_llamada("obtener_contexto", {}), _llamada("listar_controles_aplicables", {})])
    yield _resp([NS(id="malo", function=NS(name="ver_progreso", arguments="{no es json"))])  # JSON inválido
    yield _resp([_llamada("registrar_resultados", {"resultados": items[:60]})])
    yield _resp([_llamada("registrar_resultados", {"resultados": items[60:]})])
    yield _resp([_llamada("finalizar_evaluacion", {"resumen": "Cumplimiento parcial generalizado.",
                                                    "confianza": "Media", "limitaciones": "Solo declaraciones."})])
    yield _resp(texto="Evaluación completa.", fin="stop")


def guion_remediador(ev):
    codigos = [r.codigo for r in ev.resultados]
    accion = [{"descripcion": "Aprobar procedimientos", "responsable": "Gerencia general", "plazo_dias": 80,
               "evidencia_cierre": "Actas"}]
    yield _resp([_llamada("listar_brechas", {})])
    yield _resp([_llamada("crear_plan", dict(tipo="correctiva", titulo="Documentar el PIMS", brechas=codigos,
                                             causa_categoria="Documentación", causa="No hay sistema documental",
                                             porques=["a", "b", "c"], contencion="No requiere: sin exposición diaria",
                                             acciones=accion, indicador="Procedimientos aprobados", meta="100 %",
                                             verificacion_dias=60))])
    yield _resp([_llamada("finalizar_plan", {"resumen": "Causa principal: documentación."})])
    yield _resp(texto="Plan listo.", fin="stop")


def main():
    app = create_app(ConfigGemini)
    with app.app_context():
        from app.agentes import orquestador
        from app.cli import crear_demo_novasalud
        from app.extensions import db
        from app.models import Evaluacion

        # El esquema saneado no debe tener listas de tipos (Gemini no las acepta)
        ag = motor_compat.AgenteCompatOpenAI("x", "sys", HERRAMIENTAS_EVALUADOR + HERRAMIENTAS_REMEDIADOR)
        assert "['integer', 'null']" not in str(ag.definiciones) and '"null"' not in json.dumps(ag.definiciones)
        assert all("parameters" not in d["function"] for d in ag.definiciones if d["function"]["name"] == "ver_progreso")

        org = crear_demo_novasalud()
        ev = Evaluacion(organizacion_id=org.id, origen="evaluador")
        db.session.add(ev)
        db.session.commit()
        guiones = {"evaluador": guion_evaluador(org)}

        def falso(self):
            if self.nombre == "planificador" and "planificador" not in guiones:
                guiones["planificador"] = guion_remediador(db.session.get(Evaluacion, ev.id))
            return next(guiones[self.nombre])

        motor_compat.AgenteCompatOpenAI._llamar_modelo = falso
        orquestador.ejecutar_flujo(ev.id)

        ev = db.session.get(Evaluacion, ev.id)
        assert ev.estado == "completada", (ev.estado, ev.error, [(t.agente, t.nombre, t.salida[:300]) for t in ev.traza if t.tipo in ("herramienta","validacion")])
        assert ev.indice_global == 50.0, ev.indice_global
        assert all(r.tratamiento_id is None for r in ev.resultados if r.control.ambito == "Org")
        assert ev.confianza == "Baja"  # tope por falta de evidencia documental
        assert len(ev.planes) == 1 and ev.validacion["plan"]["ok"]
        assert any("no son JSON válido" in t.salida for t in ev.traza)
        print(f"OK Gemini · casillas {len(ev.resultados)} · índice {ev.indice_global} % · planes {len(ev.planes)} · "
              f"tokens {ev.tokens_entrada}/{ev.tokens_salida}")


def test_gemini_offline():
    main()


if __name__ == "__main__":
    main()
