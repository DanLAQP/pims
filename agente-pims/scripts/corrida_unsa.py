"""Corrida real del caso UNSA con el LLM del .env (producción: Gemini). Consume cuota: úsese a propósito.

  python scripts/corrida_unsa.py              crea un ciclo nuevo con AUD-2026-004, genera los planes (10.2 a–c),
                                              registra un seguimiento del plan de Tesorería (10.2 d–e), revisa el
                                              semáforo RAG y guarda las salidas en scripts/salidas_remedia/
  python scripts/corrida_unsa.py --ciclo N    reutiliza un ciclo ya planificado (solo seguimiento y salidas)
  python scripts/corrida_unsa.py --sin-seguimiento

Luego: python scripts/capturas_chat.py --preguntar --ciclo N  (entregable 4)
       python scripts/preparar_docs_para_modelo.py            (vuelve a armar el zip del entregable 1 con estas salidas)
"""
import argparse
import re
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

RAIZ_APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_APP))
load_dotenv(RAIZ_APP / ".env")
SALIDAS = Path(__file__).resolve().parent / "salidas_remedia"

# Seguimiento sintético (paso 5 de GB6-PRC-NC-01): evidencia de la primera acción y contención ejecutada
EVIDENCIA = ("Acta OTI-TES-2026-12-01: cuentas TES-GEN-01 y TES-GEN-02 deshabilitadas en el AD y en el sistema de "
             "Tesorería; 6 cuentas nominativas creadas con MFA. Adjunta captura de la consola y lista de usuarios.")
COMENTARIO = "Contención ejecutada el día 2; queda pendiente la revisión de logs de 90 días."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ciclo", type=int)
    ap.add_argument("--sin-seguimiento", action="store_true")
    a = ap.parse_args()

    from app import calculos, create_app, informe
    from app.agentes import orquestador
    from app.cli import crear_demo_unsa, importar_informe_unsa
    from app.extensions import db
    from app.models import Evaluacion, Organizacion, SeguimientoPlan

    app = create_app(marcar_huerfanas=False)
    print(f"Proveedor: {app.config['LLM_PROVIDER']} · modelo: {app.config.get('GEMINI_MODEL')}")
    with app.app_context():
        if a.ciclo:
            ev = db.get_or_404(Evaluacion, a.ciclo)
        else:
            org = Organizacion.query.filter(Organizacion.nombre.like("%UNSA%")).first() or crear_demo_unsa()
            ev = importar_informe_unsa(org)
            print(f"Ciclo #{ev.id} · {len(ev.resultados)} brechas · planificando con el LLM…")
            t0 = time.time()
            orquestador.ejecutar_flujo(ev.id)
            db.session.expire_all()
            ev = db.session.get(Evaluacion, ev.id)
            print(f"  -> {ev.estado} en {time.time() - t0:.0f} s · planes {[p.codigo for p in ev.planes]}"
                  f" · tokens {ev.tokens_entrada}/{ev.tokens_salida}")
            if ev.estado != "completada":
                sys.exit(f"El flujo terminó en «{ev.estado}»: {ev.error}")

        if not a.sin_seguimiento:
            plan = next((p for p in ev.planes for b in p.brechas if b.codigo == "H-02"), ev.planes[0])
            abierta = next((x for x in plan.acciones if x.estado != "Cerrada"), None)
            seg = SeguimientoPlan(plan_id=plan.id, fecha=ev.fecha_inicio, contencion_ejecutada=bool(plan.contencion_dias),
                                  evidencias={str(abierta.id): EVIDENCIA} if abierta else {}, comentario=COMENTARIO)
            db.session.add(seg)
            db.session.commit()
            print(f"Seguimiento de {plan.codigo} → agente verificador…")
            orquestador.ejecutar_verificacion(seg.id)
            db.session.refresh(seg)
            db.session.refresh(plan)
            print(f"  -> {seg.procesamiento} · plan {plan.estado} · {(seg.dictamen or '')[:160]}")
        escalados = orquestador.revisar_escalamientos(ev)
        t = calculos.tablero(ev)
        print(f"RAG {t['rag']} · presupuesto S/ {t['presupuesto']:,} · escalados ahora {escalados}")

        SALIDAS.mkdir(exist_ok=True)
        cli = app.test_client()
        with cli.session_transaction() as s:
            s["usuario"] = app.config["ADMIN_USER"]
        css = (RAIZ_APP / "app" / "static" / "estilo.css").read_text(encoding="utf-8")
        base = "AUD-2026-004_UNSA"
        (SALIDAS / f"plan-acciones-correctivas_{base}.md").write_text(informe.plan_acciones(ev), encoding="utf-8")
        (SALIDAS / f"escalamiento-rectorado_{base}.md").write_text(informe.comunicacion_escalamiento(ev),
                                                                   encoding="utf-8")
        html = cli.get(f"/ciclos/{ev.id}/plan.html").get_data(as_text=True)
        html = re.sub(r'<link rel="stylesheet"[^>]+>', f"<style>{css}</style>", html)
        (SALIDAS / f"plan-acciones-correctivas_{base}.html").write_text(html, encoding="utf-8")
        print(f"Salidas en {SALIDAS} · ciclo #{ev.id}")


if __name__ == "__main__":
    main()
