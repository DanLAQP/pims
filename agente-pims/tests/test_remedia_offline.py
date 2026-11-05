"""Prueba del flujo principal de Remedia SIN llamar a la API:
importar brechas del informe de Priva → planificar (10.2 a–c) → seguimiento y verificación (10.2 d–e)
→ No eficaz → replanteamiento (versión 2) → tablero.
Ejecutar:  python tests/test_remedia_offline.py
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

from app import create_app  # noqa: E402
from app.agentes import motor_compat  # noqa: E402
from app.config import Config  # noqa: E402


class ConfigPrueba(Config):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{tempfile.mkdtemp()}/remedia.db"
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
                                "function": {"name": c.function.name, "arguments": c.function.arguments}}
                               for c in self.tool_calls]
        return {k: v for k, v in d.items() if v is not None}


def _llamada(nombre, args, n=[0]):
    n[0] += 1
    return NS(id=f"c{n[0]}", function=NS(name=nombre, arguments=json.dumps(args)))


def _resp(llamadas=None, texto=None):
    return NS(choices=[NS(message=Msg(texto, llamadas), finish_reason="tool_calls" if llamadas else "stop")],
              usage=NS(prompt_tokens=100, completion_tokens=20))


ACC = lambda d, r, p: {"descripcion": d, "responsable": r, "plazo_dias": p, "evidencia_cierre": f"Prueba de {d}"}  # noqa


def guion_planificador(ev):
    nc = [r.codigo for r in ev.resultados if r.estado == "NC"]
    se = [r.codigo for r in ev.resultados if r.estado == "SE"]
    yield _resp([_llamada("listar_brechas", {})])
    yield _resp([_llamada("crear_plan", dict(
        tipo="correctiva", titulo="Designar oficial y gobierno PIMS", brechas=["B9", "B21", "B20"],
        causa_categoria="Gobierno", causa="Nadie tiene asignada la privacidad", porques=["a", "b", "c"],
        contencion="No requiere: brecha documental", acciones=[ACC("Designar oficial", "Gerencia general", 30)],
        indicador="Oficial designado con funciones", meta="1 designación firmada", verificacion_dias=30)),
        _llamada("crear_plan", dict(
            tipo="correctiva", titulo="Accesos a la HC", brechas=["B4"], causa_categoria="Tecnología",
            causa="MediCloud se implantó sin matriz de accesos aprobada", porques=["a", "b", "c"],
            contencion="Quitar lectura de HC completa a admisión", contencion_dias=7,
            acciones=[ACC("Aprobar matriz de accesos", "Dirección médica", 30),
                      ACC("Configurar perfiles", "TI", 45)],
            indicador="Usuarios de admisión con acceso a datos clínicos", meta="0", metodo="Logs",
            verificacion_dias=30, dependencias="AC-01"))])
    resto = [c for c in nc if c not in ("B9", "B21", "B20", "B4")]
    yield _resp([_llamada("crear_plan", dict(
        tipo="correctiva", titulo="Resto de brechas", brechas=resto, causa_categoria="Procedimiento",
        causa="No existen procedimientos de privacidad aprobados", porques=["a", "b", "c", "d"],
        contencion="Suspender envíos de marketing sin consentimiento", contencion_dias=5,
        acciones=[ACC("Aprobar procedimientos", "Oficial de datos personales", 90)],
        indicador="Procedimientos aprobados", meta="100 %", verificacion_dias=60))])
    yield _resp([_llamada("crear_plan", dict(
        tipo="verificacion", titulo="Verificar SE", brechas=se,
        acciones=[ACC("Recopilar evidencia", "Oficial de datos personales", 60)],
        indicador="SE reevaluadas", meta="100 %", verificacion_dias=30))])
    yield _resp([_llamada("ver_cobertura", {}), _llamada("finalizar_plan", {"resumen": "Dependencia crítica: AC-01."})])
    yield _resp(texto="Planes listos.")


def guion_verificador_1(plan):
    """Seguimiento 1: evidencia de ambas acciones, sin medición → Cerrada (intenta Eficaz y se rechaza)."""
    a1, a2 = [a.id for a in plan.acciones]
    yield _resp([_llamada("ver_plan", {})])
    yield _resp([_llamada("dictaminar_acciones", {"dictamenes": [
        {"accion_id": a1, "aceptada": True, "motivo": "Matriz firmada"},
        {"accion_id": a2, "aceptada": True, "motivo": "Capturas de perfiles"}]})])
    yield _resp([_llamada("dictaminar_plan", {"estado": "Eficaz", "fundamento": "Todo hecho y parece eficaz."})])
    yield _resp([_llamada("dictaminar_plan", {"estado": "Cerrada",
                                              "fundamento": "Acciones con evidencia; falta medir el indicador."})])
    yield _resp(texto="Plan cerrado, pendiente de verificación de eficacia.")


def guion_verificador_2(plan):
    """Seguimiento 2: medición 3 usuarios (meta 0) → No eficaz → replanteamiento."""
    yield _resp([_llamada("ver_plan", {})])
    yield _resp([_llamada("dictaminar_plan", {"estado": "No eficaz",
                                              "fundamento": "La medición (3 usuarios) no alcanza la meta de 0."})])
    yield _resp([_llamada("replantear_plan", dict(
        causa_categoria="Tecnología", causa="MediCloud se implantó sin matriz de accesos aprobada",
        porques=["a", "b", "c"], contencion="Revocar accesos", contencion_dias=3,
        acciones=[ACC("Revisar", "TI", 30)], indicador="x", meta="0", verificacion_dias=30))])  # misma causa
    yield _resp([_llamada("replantear_plan", dict(
        causa_categoria="Procedimiento", causa="No hay procedimiento de altas y bajas que revise perfiles heredados",
        porques=["a", "b", "c"], contencion="Revocar los 3 accesos", contencion_dias=3,
        acciones=[ACC("Aprobar procedimiento de altas y bajas", "TI", 40)],
        indicador="Usuarios de admisión con acceso clínico", meta="0", verificacion_dias=30))])
    yield _resp(texto="Replanteado.")


def main():
    app = create_app(ConfigPrueba)
    with app.app_context():
        from app import calculos, importador
        from app.agentes import orquestador
        from app.cli import crear_demo_novasalud, importar_informe_demo
        from app.extensions import db
        from app.informe import plan_acciones
        from app.models import Evaluacion, SeguimientoPlan

        # Importador: tabla mínima con columna Estado y controles múltiples
        org = crear_demo_novasalud()
        assert len(importador.extraer_tabla_brechas("| # | ID control | Brecha | Estado | Riesgo |\n|---|---|---|---|---|\n"
                                                    "| B1 | L1, M1 | Cámara (T6) | P | Alto |")) == 1

        ev = importar_informe_demo(org)
        assert len(ev.resultados) == 25, len(ev.resultados)
        b1 = next(r for r in ev.resultados if r.codigo == "B1")
        assert b1.controles == "L1, M1" and b1.control_id == "L1" and b1.riesgo == "Alto" and b1.tratamiento_txt == "T6"
        assert "A.7.2.1" in b1.ref_iso and "Art. 4" in b1.ref_ley
        se = sorted(r.codigo for r in ev.resultados if r.estado == "SE")
        assert "B17" in se and "B25" in se, se

        guion = {}

        def falso(self):
            if self.nombre not in guion:
                raise AssertionError(f"sin guion para {self.nombre}")
            return next(guion[self.nombre])

        motor_compat.AgenteCompatOpenAI._llamar_modelo = falso
        guion["planificador"] = guion_planificador(ev)
        orquestador.ejecutar_flujo(ev.id)
        ev = db.session.get(Evaluacion, ev.id)
        assert ev.estado == "completada", (ev.estado, ev.error)
        assert ev.validacion["plan"]["ok"], ev.validacion
        assert [p.codigo for p in ev.planes] == ["AC-01", "AC-02", "AC-03", "AC-04"]
        ac02 = ev.planes[1]

        # Seguimiento 1: contención + evidencia de una sola acción (la otra sin evidencia no puede aceptarse)
        a1, a2 = ac02.acciones
        seg = SeguimientoPlan(plan_id=ac02.id, fecha=ev.fecha_inicio, contencion_ejecutada=True,
                              evidencias={str(a1.id): "Matriz de accesos firmada por Dirección médica",
                                          str(a2.id): "Capturas de perfiles en MediCloud"})
        db.session.add(seg)
        db.session.commit()
        guion["verificador"] = guion_verificador_1(ac02)
        orquestador.ejecutar_verificacion(seg.id)
        db.session.refresh(ac02)
        assert ac02.estado == "Cerrada", ac02.estado
        assert ac02.contencion_ejecutada == ev.fecha_inicio
        assert all(a.estado == "Cerrada" for a in ac02.acciones)

        # Seguimiento 2: medición no alcanza la meta → No eficaz → v2
        seg2 = SeguimientoPlan(plan_id=ac02.id, fecha=ev.fecha_inicio, medicion="3 usuarios con acceso clínico")
        db.session.add(seg2)
        db.session.commit()
        guion["verificador"] = guion_verificador_2(ac02)
        orquestador.ejecutar_verificacion(seg2.id)
        db.session.refresh(ac02)
        db.session.refresh(seg2)
        assert seg2.estado_resultante == "No eficaz" and seg2.procesamiento == "listo"
        assert ac02.version == 2 and ac02.estado == "Abierta" and len(ac02.historial) == 1
        assert ac02.causa_categoria == "Procedimiento"
        traza = " ".join(t.salida for t in ev.traza)
        assert "ningún" not in traza  # sanity
        assert "solo se dictamina con una medición" in traza, "debe rechazar Eficaz sin medición"
        assert "no puede ser idéntica" in traza, "debe rechazar la misma causa raíz"

        t = calculos.tablero(ev)
        # tras replantear, la v2 exige una contención nueva (aún no ejecutada)
        assert t["contenciones"] == {"requeridas": 2, "a_tiempo": 0} and t["total"] == 4, t
        assert t["categorias"]["Gobierno"] == 1 and t["por_estado"]["Abierta"] == 4, t
        md = plan_acciones(ev)
        assert "versión 2" in md and "Versión 1 (No eficaz)" in md and "## 5. Tablero de seguimiento" in md

        cliente = app.test_client()
        with cliente.session_transaction() as s:
            s["usuario"] = "admin"
            s["csrf"] = "tok"
        for url in ("/", f"/organizaciones/{org.id}", f"/ciclos/{ev.id}", f"/ciclos/{ev.id}/traza",
                    f"/ciclos/{ev.id}/plan.html", f"/ciclos/{ev.id}/plan.md", f"/api/ciclos/{ev.id}"):
            r = cliente.get(url)
            assert r.status_code == 200, (url, r.status_code)
        html = cliente.get(f"/ciclos/{ev.id}").get_data(as_text=True)
        assert "Registrar avance para el agente verificador" in html and "Cronograma" in html
        # Importar por la web
        tabla = Path("app/datos/informe-novasalud.md").read_text(encoding="utf-8")
        r = cliente.post(f"/organizaciones/{org.id}/importar", data={"csrf": "tok", "texto": tabla})
        assert r.status_code == 302 and "/ciclos/" in r.headers["Location"]
        nuevo = int(re.search(r"/ciclos/(\d+)", r.headers["Location"]).group(1))
        assert len(db.session.get(Evaluacion, nuevo).resultados) == 25
        print(f"OK Remedia · brechas 25 (SE {len(se)}) · planes {len(ev.planes)} · AC-02 v{ac02.version} · "
              f"contención a tiempo {t['contencion_a_tiempo']} %")


def test_remedia_offline():
    main()


if __name__ == "__main__":
    main()
