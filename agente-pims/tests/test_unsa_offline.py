"""Prueba del procedimiento GB6-PRC-NC-01 (UNSA) SIN llamar a la API:
caso AUD-2026-004 → planificador con presupuesto, NC similares, reincidencia y cambios al SGPI (códigos CAPA-26-004-R01…)
→ semáforo RAG → No eficaz escala a Rectorado → plan vencido escalado por revisar_escalamientos → comunicación.
Ejecutar:  python tests/test_unsa_offline.py
"""
import os
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

from test_remedia_offline import ConfigPrueba, _llamada, _resp  # noqa: E402

from app import create_app  # noqa: E402
from app.agentes import motor_compat  # noqa: E402


def ACC(d, r, p, soles=None):
    a = {"descripcion": d, "responsable": r, "plazo_dias": p, "evidencia_cierre": f"Prueba de {d}"}
    if soles is not None:
        a["presupuesto_soles"] = soles
    return a


PLAN_MAYORES = dict(
    tipo="correctiva", titulo="Garantías del encargado y transferencias de Tesorería", brechas=["H-02", "H-08"],
    causa_categoria="Proveedores", causa="Los contratos con encargados no incluyen cláusulas de protección de datos "
    "porque la plantilla de Logística no fue actualizada tras la Ley 29733", porques=["a", "b", "c", "d", "e"],
    contencion="Suspender envíos de planillas al proveedor sin adenda", contencion_dias=5,
    indicador="Contratos de encargados con adenda de datos", meta="100 %", metodo="Revisión de contratos",
    verificacion_dias=60)


def guion_planificador():
    yield _resp([_llamada("listar_brechas", {}), _llamada("buscar_nc_similares", {"consulta": "Tesorería garantías"})])
    # 1) sin presupuesto ni NC similares ni cambios al SGPI → rechazado por el código
    yield _resp([_llamada("crear_plan", dict(PLAN_MAYORES, acciones=[ACC("Firmar adendas", "Oficina de Logística", 45)]))])
    yield _resp([_llamada("crear_plan", dict(
        PLAN_MAYORES, acciones=[ACC("Firmar adendas con cláusulas de datos", "Oficina de Logística", 45, 12000),
                                ACC("Actualizar plantilla contractual", "Oficina de Asesoría Jurídica", 30, 0)],
        nc_similares="CAPA-26-004-04 y CAPA-26-004-15 (Tesorería) siguen abiertas; mismo proveedor.",
        reincidencia_de="CAPA-2022-002-04",
        cambios_sgpi="GB6-PRC-NC-01 (anexo de encargados), SoA GB2-SOA-01 control A.3.16"))])
    yield _resp([_llamada("crear_plan", dict(
        tipo="correctiva", titulo="Controles menores de la auditoría", brechas=["H-01", "H-04", "H-06"],
        causa_categoria="Procedimiento", causa="No existe un procedimiento que asigne la revisión periódica de "
        "accesos y retención en las filiales", porques=["a", "b", "c"], contencion="No requiere: brecha documental",
        acciones=[ACC("Aprobar procedimiento de revisión", "OSI / DPO", 60, 3500)],
        indicador="Revisiones trimestrales ejecutadas", meta="4 de 4", verificacion_dias=90,
        nc_similares="Revisé la bitácora GB6-REG-NC-01: no hay CAPAs anteriores sobre este tema.",
        cambios_sgpi="Ninguno: el procedimiento nuevo se agrega al listado maestro"))])
    yield _resp([_llamada("crear_plan", dict(
        tipo="correctiva", titulo="Observaciones de mejora", brechas=["H-03", "H-05", "H-07"],
        causa_categoria="Documentación", causa="Las observaciones de la auditoría no tienen dueño ni fecha "
        "porque el informe no las asigna", porques=["a", "b", "c"], contencion="No requiere: observaciones",
        acciones=[ACC("Asignar dueños y fechas", "OSI / DPO", 90, 0)],
        indicador="Observaciones con dueño", meta="3 de 3", verificacion_dias=60,
        nc_similares="Sin antecedentes en el muestreo de eficacia GB6-INF-EFI-01.",
        cambios_sgpi="Tablero GB8-KPI-TAB-01"))])
    yield _resp([_llamada("ver_cobertura", {}), _llamada("finalizar_plan", {"resumen": "Prioridad: R01 (mayores)."})])
    yield _resp(texto="Planes listos.")


def guion_verificador(plan):
    yield _resp([_llamada("ver_plan", {})])
    yield _resp([_llamada("dictaminar_acciones", {"dictamenes": [
        {"accion_id": a.id, "aceptada": True, "motivo": "Evidencia adjunta"} for a in plan.acciones]})])
    yield _resp([_llamada("dictaminar_plan", {"estado": "No eficaz",
                                              "fundamento": "La medición (60 %) no alcanza la meta del 100 %."})])
    yield _resp(texto="No eficaz; debe replantearse.")


def main():
    app = create_app(ConfigPrueba)
    with app.app_context():
        from app import calculos
        from app.agentes import herramientas, orquestador
        from app.agentes.motor import Contexto
        from app.cli import crear_demo_unsa, importar_informe_unsa
        from app.extensions import db
        from app.informe import comunicacion_escalamiento, plan_acciones
        from app.models import Evaluacion, SeguimientoPlan

        org = crear_demo_unsa()
        ev = importar_informe_unsa(org)
        assert calculos.es_unsa(ev) and ev.prefijo_capa == "CAPA-26-004-R"

        # listar_brechas informa el procedimiento interno; buscar_nc_similares encuentra la bitácora
        ctx = Contexto(ev.id, "planificador", {})
        lb = herramientas.listar_brechas(ctx)
        assert lb["procedimiento_interno"]["codigo_planes"].startswith("CAPA-26-004-R"), lb["procedimiento_interno"]
        sim = herramientas.buscar_nc_similares(ctx, "Tesorería garantías encargado")
        assert sim["capas_bitacora"] or sim["fragmentos"], sim

        guion = {"planificador": guion_planificador()}
        motor_compat.AgenteCompatOpenAI._llamar_modelo = lambda self: next(guion[self.nombre])
        orquestador.ejecutar_flujo(ev.id)
        ev = db.session.get(Evaluacion, ev.id)
        assert ev.estado == "completada", (ev.estado, ev.error)
        assert [p.codigo for p in ev.planes] == ["CAPA-26-004-R01", "CAPA-26-004-R02", "CAPA-26-004-R03"]
        traza = " ".join(t.salida for t in ev.traza)
        assert "presupuesto_soles" in traza and "paso 3" in traza and "paso 8" in traza, "debe rechazar sin paso 3/4/8"
        r01 = ev.planes[0]
        assert calculos.presupuesto_plan(r01) == 12000 and r01.reincidencia_de == "CAPA-2022-002-04"
        assert calculos.rag_plan(r01) == ("ÁMBAR", "En curso dentro del plazo")
        t = calculos.tablero(ev)
        assert t["presupuesto"] == 15500 and t["rag"]["ÁMBAR"] == 3 and not t["por_escalar"], t
        assert any("CAPA-2022-002-04" in x for x in t["reincidencia"]), t["reincidencia"]

        # No eficaz → ROJO → escalado automático a Rectorado (paso 7)
        seg = SeguimientoPlan(plan_id=r01.id, fecha=ev.fecha_inicio, contencion_ejecutada=True,
                              medicion="60 % de contratos con adenda",
                              evidencias={str(a.id): "Adendas firmadas" for a in r01.acciones})
        db.session.add(seg)
        db.session.commit()
        guion["verificador"] = guion_verificador(r01)
        orquestador.ejecutar_verificacion(seg.id)
        db.session.refresh(r01)
        assert r01.estado == "No eficaz" and r01.escalado and "Medición" in r01.escalamiento, (r01.estado, r01.escalado)
        assert any(x.tipo == "escalamiento" for x in ev.traza)

        # Inicio hace 200 días: R02 y R03 quedan vencidos (ROJO) y la revisión del paso 7 los escala
        ev.fecha_inicio = ev.fecha_inicio - timedelta(days=200)
        db.session.commit()
        assert calculos.rag_plan(ev.planes[1])[0] == "ROJO"
        cliente = app.test_client()
        with cliente.session_transaction() as s:
            s["usuario"] = "admin"
            s["csrf"] = "tok"
        r = cliente.post(f"/ciclos/{ev.id}/escalamientos", data={"csrf": "tok"})
        assert r.status_code == 302, r.status_code
        db.session.refresh(ev)
        assert all(p.escalado for p in ev.planes), [(p.codigo, p.escalado) for p in ev.planes]
        assert orquestador.revisar_escalamientos(ev) == []  # idempotente

        com = comunicacion_escalamiento(ev)
        assert "Rectorado" in com and "CAPA-26-004-R01" in com and "S/ 12,000" in com
        md = plan_acciones(ev)
        assert "GB6-PRC-NC-01" in md and "Presupuesto (paso 4)" in md and "Escalado a Rectorado" in md
        for url in (f"/ciclos/{ev.id}", f"/ciclos/{ev.id}/escalamiento.html", f"/ciclos/{ev.id}/escalamiento.md",
                    f"/ciclos/{ev.id}/plan.html"):
            r = cliente.get(url)
            assert r.status_code == 200, (url, r.status_code)
        html = cliente.get(f"/ciclos/{ev.id}").get_data(as_text=True)
        assert "rag-ROJO" in html and "Revisar semáforo" in html and "S/ 12,000" in html
        # Paso 3 en un ciclo posterior: encuentra el plan de Remedia del ciclo anterior (reincidencia)
        ev2 = importar_informe_unsa(org)
        prev = herramientas.buscar_nc_similares(Contexto(ev2.id, "planificador", {}), "contratos encargados Tesorería")
        assert any(x["codigo"] == "CAPA-26-004-R01" and x["ciclo"] == ev.id for x in prev["planes_remedia_anteriores"]),             prev["planes_remedia_anteriores"]
        assert all(x["ciclo"] != ev2.id for x in prev["planes_remedia_anteriores"])
        print(f"OK UNSA · planes {[p.codigo for p in ev.planes]} · presupuesto S/ {t['presupuesto']:,} · "
              f"escalados {len([p for p in ev.planes if p.escalado])}")


def test_unsa_offline():
    main()


if __name__ == "__main__":
    main()
