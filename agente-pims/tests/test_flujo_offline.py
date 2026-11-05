"""Prueba de extremo a extremo SIN llamar a la API: un "modelo" guionizado invoca las herramientas reales.
Ejecutar:  python -m pytest -q tests   (o)   python tests/test_flujo_offline.py
"""
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""
os.environ.setdefault("ANTHROPIC_API_KEY", "sk-test")

from app import create_app  # noqa: E402
from app.agentes import motor  # noqa: E402
from app.config import Config  # noqa: E402


class ConfigPrueba(Config):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{tempfile.mkdtemp()}/prueba.db"
    VALIDATION_RETRIES = 1
    LLM_PROVIDER = "anthropic"


def _uso(nombre, entrada, n=[0]):
    n[0] += 1
    return NS(type="tool_use", id=f"tu_{n[0]}", name=nombre, input=entrada)


def _resp(bloques, stop="tool_use"):
    return NS(content=bloques, stop_reason=stop,
              usage=NS(input_tokens=100, output_tokens=50, cache_read_input_tokens=0, cache_creation_input_tokens=0))


def guion_evaluador(org):
    """Registra todo como NC salvo G4 (C con evidencia), deja 3 casillas sin evaluar para probar el validador."""
    from app import calculos
    casillas = calculos.casillas_esperadas(org)
    items = []
    for cid, tid in casillas[:-3]:
        if cid == "G4":
            items.append(dict(control_id=cid, tratamiento_id=tid, estado="C", evidencia="Constancia de inscripción del banco Pacientes",
                              hallazgo="Inscrito"))
        elif cid == "D3":
            items.append(dict(control_id=cid, tratamiento_id=tid, estado="NA", evidencia="", hallazgo="",
                              justificacion="No hay decisiones automatizadas"))
        else:
            items.append(dict(control_id=cid, tratamiento_id=tid, estado="NC", evidencia="No proporcionada",
                              hallazgo="No existe el control", impacto=3, probabilidad=2,
                              recomendacion="Implementar el control con un entregable documentado",
                              responsable="Oficial de datos personales"))
    # Un C sin evidencia que debe ser rechazado por la regla de calidad
    items.append(dict(control_id="G1", tratamiento_id=None, estado="C", evidencia="", hallazgo="x"))
    yield _resp([_uso("obtener_contexto", {}), _uso("listar_controles_aplicables", {})])
    yield _resp([_uso("registrar_resultados", {"resultados": items})])
    yield _resp([NS(type="text", text="Evaluación registrada parcialmente.")], stop="end_turn")
    # Tras la retroalimentación del validador: no completa (prueba el fallback a SE) pero finaliza
    yield _resp([_uso("finalizar_evaluacion", {"resumen": "Cumplimiento bajo.", "confianza": "Alta",
                                                "limitaciones": "Basado en declaraciones."})])
    yield _resp([NS(type="text", text="No pude completar.")], stop="end_turn")
    yield _resp([NS(type="text", text="Listo.")], stop="end_turn")


def guion_remediador(ev):
    nc = [r.codigo for r in ev.resultados if r.estado in ("NC", "P")]
    se = [r.codigo for r in ev.resultados if r.estado == "SE"]
    accion = [{"descripcion": "Aprobar procedimiento", "responsable": "Oficial de datos personales",
               "plazo_dias": 60, "evidencia_cierre": "Acta de aprobación"}]
    yield _resp([_uso("listar_brechas", {})])
    # Primer intento inválido (causa prohibida) -> la herramienta debe rechazarlo
    yield _resp([_uso("crear_plan", dict(tipo="correctiva", titulo="Gobierno", brechas=nc, causa_categoria="Gobierno",
                                         causa="Error humano", porques=["a", "b", "c"], contencion="No requiere: x",
                                         acciones=accion, indicador="ind", meta="100 %", verificacion_dias=45))])
    yield _resp([_uso("crear_plan", dict(tipo="correctiva", titulo="Gobierno", brechas=nc, causa_categoria="Gobierno",
                                         causa="No hay rol asignado para privacidad", porques=["a", "b", "c"],
                                         contencion="Suspender envíos", contencion_dias=7, acciones=accion,
                                         indicador="ind", meta="100 %", verificacion_dias=45))])
    yield _resp([NS(type="text", text="Planes creados.")], stop="end_turn")
    yield _resp([NS(type="text", text="Sigo sin los SE.")], stop="end_turn")
    yield _resp([NS(type="text", text="ok")], stop="end_turn")
    assert se is not None


def main():
    app = create_app(ConfigPrueba)
    with app.app_context():
        from app.agentes import orquestador
        from app.cli import crear_demo_novasalud
        from app.extensions import db
        from app.informe import informe_brechas, plan_acciones
        from app.models import Evaluacion

        org = crear_demo_novasalud()
        ev = Evaluacion(organizacion_id=org.id, origen="evaluador")
        db.session.add(ev)
        db.session.commit()

        guiones = {"evaluador": guion_evaluador(org)}

        def falso_llamar(self):
            if self.nombre == "planificador" and "planificador" not in guiones:
                guiones["planificador"] = guion_remediador(db.session.get(Evaluacion, ev.id))
            return next(guiones[self.nombre])

        motor.Agente._llamar_modelo = falso_llamar
        orquestador.ejecutar_flujo(ev.id)

        ev = db.session.get(Evaluacion, ev.id)
        assert ev.estado == "completada", (ev.estado, ev.error)
        estados = {r.estado for r in ev.resultados}
        assert "SE" in estados, "las casillas faltantes deben quedar como SE"
        assert all(r.riesgo for r in ev.resultados if r.estado in ("NC", "P", "SE"))
        # G1 con C sin evidencia fue rechazado -> no puede quedar en C
        assert not any(r.control_id == "G1" and r.estado == "C" for r in ev.resultados)
        assert ev.confianza == "Baja", (ev.confianza, ev.resumen, [(t.agente, t.tipo, t.nombre, t.salida[:120]) for t in ev.traza])
        assert ev.indice_global is not None and 0 <= ev.indice_global < 10
        tipos = [p.tipo for p in ev.planes]
        assert tipos.count("correctiva") == 1 and "verificacion" in tipos
        assert ev.validacion["plan"]["ok"]
        # Agravante: L3 sobre datos sensibles -> Alto
        l3 = [r for r in ev.resultados if r.control_id == "L3" and r.tratamiento and r.tratamiento.datos_sensibles]
        assert l3 and all(r.riesgo == "Alto" for r in l3)
        inf, plan = informe_brechas(ev), plan_acciones(ev)
        assert "## 8. Próximos pasos sugeridos" in inf and "## 6. Limitaciones y supuestos" in plan
        assert any(t.nombre == "crear_plan" and "Error humano" in t.entrada for t in ev.traza)

        cliente = app.test_client()
        with cliente.session_transaction() as s:
            s["usuario"] = "admin"
        for url in ("/", f"/organizaciones/{org.id}", f"/ciclos/{ev.id}", f"/ciclos/{ev.id}/traza",
                    f"/ciclos/{ev.id}/informe.html", f"/ciclos/{ev.id}/plan.md", "/controles",
                    f"/api/ciclos/{ev.id}", "/salud"):
            r = cliente.get(url)
            assert r.status_code == 200, (url, r.status_code)
        assert cliente.post(f"/organizaciones/{org.id}/evaluar").status_code == 400  # sin CSRF
        print(f"OK · casillas {len(ev.resultados)} · índice {ev.indice_global} % · planes {len(ev.planes)} · "
              f"traza {len(ev.traza)} eventos")


def test_flujo_offline():
    main()


if __name__ == "__main__":
    main()
