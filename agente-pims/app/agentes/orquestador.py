"""Orquestador de Remedia: coordina skills, agentes y validaciones del ciclo de acción correctiva
(ISO/IEC 27001 cl. 10.2, heredada por ISO/IEC 27701).

  ENTRADA (A1: brechas)
    ├─ a) Importar la sección 5 de un informe de evaluación (Priva)        ← flujo principal
    └─ b) Opcional: Agente Evaluador (skill evaluacion-pims) + validador + índice

  FLUJO 1 · PLANIFICACIÓN (cl. 10.2 a–c)
    Agente Planificador (skill acciones-correctivas)
      listar_brechas → agrupar por causa → crear_plan (contención, 5 porqués, acciones, evidencia, indicador)
    Validador de cobertura ─┐ faltan → retroalimenta al planificador (N reintentos)
                            └ SE pendientes → plan de verificación automático

  FLUJO 2 · SEGUIMIENTO (cl. 10.2 d–g), por cada avance que registra el responsable
    Agente Verificador
      ver_plan → dictaminar_acciones (acepta/rechaza evidencia) → dictaminar_plan
      (En curso / Cerrada / Eficaz / No eficaz) → si No eficaz: replantear_plan (nueva causa raíz, versión +1)
    Reglas en código: sin evidencia no se cierra una acción; sin medición no hay dictamen de eficacia.

  SALIDA: plan de acciones correctivas + tablero (avance, eficacia, vencidas, contención, reincidencia) + traza
"""
import logging
import re
import threading
from datetime import date

from flask import current_app

from .. import calculos
from ..extensions import db
from ..models import Accion, Evaluacion, PlanAccion, ResultadoControl, SeguimientoPlan, ahora
from .herramientas import HERRAMIENTAS_EVALUADOR, HERRAMIENTAS_REMEDIADOR, HERRAMIENTAS_VERIFICADOR
from .motor import AgenteDetenido, Contexto, registrar_traza
from .motor_compat import crear_agente

log = logging.getLogger(__name__)

ADAPTACION_EVALUADOR = """
## Adaptación al entorno del agente (prevalece sobre el Paso 1 y el Paso 6 del skill)
- Operas de forma autónoma dentro de una aplicación: NO puedes hacer preguntas al usuario. El contexto ya fue
  recopilado (obtener_contexto). Lo que falte se clasifica como **SE (Sin evidencia)**; nunca inventes hechos.
- Trabaja así: 1) obtener_contexto y listar_controles_aplicables; 2) consulta las referencias que necesites;
  3) registra TODAS las casillas con registrar_resultados (en lotes de hasta ~25), primero los controles Org y
  luego, tratamiento por tratamiento, los controles Trat; 4) ver_progreso hasta que no falte ninguna;
  5) finalizar_evaluacion.
- Para cada brecha (P, NC, SE) indica impacto y probabilidad (1–3) según criterios-clasificacion; el sistema
  calcula el nivel de riesgo, los agravantes, el horizonte y el índice. No los calcules tú.
- Tu salida alimenta al agente de acciones correctivas: escribe hallazgos y recomendaciones concretos.
- Al terminar responde con un párrafo breve; no repitas la matriz.
"""

ADAPTACION_PLANIFICADOR = """
## Adaptación al entorno del agente (prevalece sobre las entradas A2–A4 y el Paso 6 del skill)
- Operas de forma autónoma: NO puedes preguntar al usuario. La fecha de inicio del plan es la indicada en
  listar_brechas y no hay restricciones informadas salvo que el contexto diga otra cosa.
- Trabaja así: 1) listar_brechas; 2) agrupa por causa raíz común; 3) crea los planes con crear_plan **en orden
  de riesgo (Alto primero) y dejando primero los planes de los que dependen otros** (p. ej., designar al
  oficial de datos), para que la numeración AC-01, AC-02… respete la prioridad; 4) crea planes de tipo
  'verificacion' para las brechas SE; 5) ver_cobertura hasta que no quede ninguna; 6) finalizar_plan.
- Si crear_plan devuelve errores de calidad, corrígelos y vuelve a intentarlo.
- Si una brecha ya tiene "planes_existentes" (ejecución reanudada), no la vuelvas a planificar.
- El documento final lo genera el sistema; al terminar responde con un párrafo breve.
"""

ADAPTACION_UNSA = """
## Procedimiento interno de la organización: GB6-PRC-NC-01 (UNSA) — prevalece sobre el skill donde agrega exigencias
La UNSA trata cada no conformidad en 8 pasos. Además de lo que pide el skill, en CADA plan:
- Paso 3 · Antes de crear el plan llama a buscar_nc_similares con el tema de la NC. Registra en `nc_similares` qué
  NC/CAPAs anteriores encontraste (bitácora, registros y `planes_remedia_anteriores` de otros ciclos) y tu conclusión. Si una CAPA anterior trató el mismo problema (p. ej. una cerrada
  con una circular o declarada "No eficaz" en el muestreo), la NC es una **reincidencia**: pon su código en
  `reincidencia_de` y haz que la causa raíz explique por qué la acción anterior no la eliminó.
- Paso 4 · Cada acción lleva `presupuesto_soles` (entero; 0 si se ejecuta con recursos internos). Estímalo de forma
  razonable y coherente con los montos de la bitácora; no lo dejes vacío.
- Paso 8 · `cambios_sgpi`: qué documentos del SGPI se actualizan (p. ej. GB6-PRC-NC-01, SoA GB2-SOA-01, tablero
  GB8-KPI-TAB-01, PTR GB1-PTR-01) o "Ninguno: motivo".
- Los responsables son roles de la UNSA (OSI / DPO, Oficina de Tecnologías de Información, Oficina de Tesorería,
  Coordinación de la Filial Camaná, etc.), uno por acción.
- El semáforo RAG y el escalamiento a Rectorado (paso 7) los calcula el sistema: no los inventes.
"""

INSTRUCCIONES_VERIFICADOR = """Eres el Agente Verificador de Remedia. Ejecutas los pasos 5 (evidencia de cierre y
verificación de eficacia) del skill de acciones correctivas, que se reproduce más abajo, y los literales d) y e)
de la cláusula 10.2 de ISO/IEC 27001: revisar la eficacia de la acción y, si no fue eficaz, repetir el análisis.

## Cómo trabajas
1. ver_plan: lee el plan y el seguimiento que registró el responsable.
2. dictaminar_acciones: para cada acción con evidencia presentada, acéptala solo si la evidencia prueba el
   entregable esperado (documento, registro, captura, acta). Una afirmación sin soporte ("ya se hizo") se rechaza.
   No dictamines acciones sin evidencia presentada.
3. dictaminar_plan:
   - "En curso" si aún quedan acciones abiertas.
   - "Cerrada" si todas las acciones tienen evidencia aceptada pero no hay medición del indicador.
   - "Eficaz" si hay medición y alcanza la meta; "No eficaz" si hay medición y no la alcanza.
   Fundamenta comparando evidencia y medición con la meta. Puedes advertir si la medición se tomó antes de
   los días de verificación previstos tras el cierre.
4. Si el plan quedó "No eficaz": replantear_plan con un nuevo análisis de 5 porqués que explique por qué la
   acción anterior no eliminó la causa; la nueva causa debe ser distinta y las acciones nuevas.
5. Responde con un párrafo breve que resuma el dictamen.

No puedes preguntar al usuario. No inventes evidencia ni mediciones. El sistema rechaza los dictámenes que
incumplen las reglas; si una herramienta devuelve error, corrige y reintenta.
"""


def _skill(nombre: str) -> str:
    texto = (current_app.config["SKILLS_DIR"] / nombre / "SKILL.md").read_text(encoding="utf-8")
    return re.sub(r"^---.*?---\s*", "", texto, count=1, flags=re.S)  # quita el frontmatter


def _referencia(ruta: str) -> str:
    return (current_app.config["SKILLS_DIR"] / ruta).read_text(encoding="utf-8")


def crear_evaluador():
    prompt = ("Eres el Agente Evaluador PIMS (fase previa a Remedia). Ejecutas el siguiente skill.\n\n"
              + _skill("evaluacion-pims") + ADAPTACION_EVALUADOR
              + "\n\n# Referencia precargada: criterios de clasificación\n"
              + _referencia("evaluacion-pims/referencias/criterios-clasificacion.md"))
    return crear_agente("evaluador", prompt, HERRAMIENTAS_EVALUADOR)


def crear_planificador(ev=None):
    prompt = ("Eres el Agente Planificador de Remedia. Ejecutas el siguiente skill.\n\n"
              + _skill("acciones-correctivas") + ADAPTACION_PLANIFICADOR
              + (ADAPTACION_UNSA if ev is not None and calculos.es_unsa(ev) else "")
              + "\n\n# Referencia precargada: criterios de acciones\n"
              + _referencia("acciones-correctivas/referencias/criterios-acciones.md"))
    return crear_agente("planificador", prompt, HERRAMIENTAS_REMEDIADOR)


def crear_verificador():
    prompt = (INSTRUCCIONES_VERIFICADOR + "\n\n# Skill de referencia\n" + _skill("acciones-correctivas")
              + "\n\n# Criterios de acciones\n" + _referencia("acciones-correctivas/referencias/criterios-acciones.md"))
    return crear_agente("verificador", prompt, HERRAMIENTAS_VERIFICADOR)


# ---------------------------------------------------------------- utilidades de estado
def _fase(ev: Evaluacion, estado: str, detalle: str):
    ev.estado, ev.fase_detalle = estado, detalle
    db.session.commit()
    registrar_traza(ev.id, "orquestador", "fase", estado, "", detalle)


def _completar_faltantes_como_se(ev: Evaluacion, faltantes: list):
    """Regla del skill: lo no evaluado no se asume conforme -> SE con riesgo Medio (2x2)."""
    org = ev.organizacion
    for f in faltantes:
        trat = next((t for t in org.tratamientos if t.id == f["tratamiento_id"]), None)
        riesgo, agravante = calculos.calcular_riesgo(f["control"], "SE", 2, 2, trat, org)
        db.session.add(ResultadoControl(
            evaluacion_id=ev.id, control_id=f["control"], tratamiento_id=f["tratamiento_id"], estado="SE",
            evidencia="No proporcionada", hallazgo="El agente no evaluó esta casilla; se marca Sin evidencia.",
            impacto=2, probabilidad=2, riesgo=riesgo, agravante=agravante,
            recomendacion="Recopilar evidencia del control y reevaluarlo.", responsable="Oficial de datos personales",
            horizonte=calculos.HORIZONTE[riesgo]))
    db.session.commit()


def _plan_verificacion_automatico(ev: Evaluacion, codigos: list):
    sel = [r for r in ev.resultados if r.codigo in codigos]
    if not sel:
        return
    plan = PlanAccion(evaluacion_id=ev.id, codigo=calculos.siguiente_codigo(ev), tipo="verificacion",
                      titulo="Verificación de controles sin evidencia (generado por el orquestador)",
                      riesgo="Medio", contencion="No requiere: se trata de recopilar evidencia.",
                      indicador="Controles SE reevaluados / total SE × 100", meta="100 %",
                      metodo="Revisión documental y nueva evaluación", verificacion_dias=30,
                      cambios_sgpi="Ninguno: solo se recopila evidencia")
    plan.brechas = sel
    plan.acciones.append(Accion(descripcion="Recopilar la evidencia de los controles listados y reevaluarlos",
                                responsable="Oficial de datos personales", plazo_dias=60,
                                evidencia_cierre="Nueva evaluación con los controles reclasificados",
                                presupuesto=0))
    db.session.add(plan)
    db.session.commit()


# ---------------------------------------------------------------- fase previa opcional: evaluación
def _fase_evaluacion(ev: Evaluacion, reintentos: int):
    _fase(ev, "evaluando", "Agente evaluador contrastando tratamientos con la matriz de controles")
    evaluador = crear_evaluador()
    ctx = Contexto(ev.id, "evaluador")
    evaluador.ejecutar(ctx, f"Evalúa el cumplimiento PIMS de la organización de la evaluación #{ev.id}.")

    _fase(ev, "validando", "Validando cobertura de la matriz y reglas de calidad")
    for intento in range(reintentos + 1):
        db.session.refresh(ev)
        v = calculos.validar_evaluacion(ev)
        registrar_traza(ev.id, "validador", "validacion", f"evaluacion#{intento + 1}", "", v)
        if v["ok"] and ev.resumen:
            break
        if intento == reintentos:
            if v["faltantes"]:
                _completar_faltantes_como_se(ev, v["faltantes"])
            if not ev.resumen:
                ev.resumen = "Resumen no proporcionado por el agente."
                ev.confianza = "Baja"
                db.session.commit()
            break
        evaluador.ejecutar(ctx, (
            f"El validador encontró {len(v['faltantes'])} casillas sin evaluar"
            f"{'' if ev.resumen else ' y la evaluación no está finalizada'}. Faltantes: "
            f"{v['faltantes'][:60]}. Complétalas y llama a finalizar_evaluacion."))

    db.session.refresh(ev)
    ev.indice_global, ev.indice_dominios = calculos.indice(ev.resultados)
    ev.validacion = {"evaluacion": calculos.validar_evaluacion(ev)}
    db.session.commit()


# ---------------------------------------------------------------- flujo 1: planificación
def _fase_planificacion(ev: Evaluacion, reintentos: int):
    if not any(r.estado in calculos.BRECHAS for r in ev.resultados):
        return
    _fase(ev, "remediando", "Agente planificador elaborando los planes de acción correctiva")
    planificador = crear_planificador(ev)
    ctx = Contexto(ev.id, "planificador")
    existentes = len(ev.planes)
    planificador.ejecutar(ctx, f"Elabora el plan de acciones correctivas del ciclo #{ev.id}."
                          + (f" Se reanuda una ejecución interrumpida: ya existen {existentes} planes." if existentes else ""))

    for intento in range(reintentos + 1):
        db.session.refresh(ev)
        cob = calculos.validar_cobertura_plan(ev)
        registrar_traza(ev.id, "validador", "validacion", f"plan#{intento + 1}", "", cob)
        if cob["ok"]:
            break
        if intento == reintentos:
            _plan_verificacion_automatico(ev, cob["se_sin_verificacion"])
            break
        planificador.ejecutar(ctx, (
            f"El validador encontró brechas sin plan: NC/P {cob['brechas_sin_plan']}; "
            f"SE sin verificación {cob['se_sin_verificacion']}. Créalos y llama a finalizar_plan."))
    db.session.refresh(ev)
    ev.validacion = {**(ev.validacion or {}), "plan": calculos.validar_cobertura_plan(ev)}
    db.session.commit()


def ejecutar_flujo(evaluacion_id: int):
    ev = db.session.get(Evaluacion, evaluacion_id)
    reintentos = current_app.config["VALIDATION_RETRIES"]
    try:
        if not ev.fecha_inicio:
            ev.fecha_inicio = date.today()
            db.session.commit()
        if ev.origen == "evaluador" and ev.indice_global is None:  # al reanudar no se repite la evaluación
            _fase_evaluacion(ev, reintentos)
        _fase_planificacion(ev, reintentos)
        ev.finalizado = ahora()
        db.session.commit()
        _fase(ev, "completada", "Plan de acciones correctivas listo para seguimiento")
    except AgenteDetenido as e:
        _marcar_error(evaluacion_id, str(e))
    except Exception as e:
        log.exception("Fallo del flujo")
        _marcar_error(evaluacion_id, f"{type(e).__name__}: {e}")


def _marcar_error(evaluacion_id, mensaje):
    db.session.rollback()
    ev = db.session.get(Evaluacion, evaluacion_id)
    ev.error = mensaje
    _fase(ev, "error", mensaje)


# ---------------------------------------------------------------- paso 7 GB6-PRC-NC-01: escalamiento a Rectorado
def escalar_plan(plan, motivo: str):
    """Regla del procedimiento UNSA: todo plan en ROJO se escala a Rectorado. Lo decide el código, no el modelo."""
    plan.escalado = date.today()
    plan.escalamiento = motivo
    db.session.commit()
    registrar_traza(plan.evaluacion_id, "orquestador", "escalamiento", plan.codigo, "",
                    f"{plan.codigo} en ROJO escalado a Rectorado (GB6-PRC-NC-01 paso 7): {motivo}")


def revisar_escalamientos(ev) -> list[str]:
    """Recorre los planes del ciclo y escala los que están en ROJO y aún no se escalaron. Devuelve los códigos."""
    if not calculos.es_unsa(ev):
        return []
    nuevos = []
    for p in ev.planes:
        color, motivo = calculos.rag_plan(p)
        if color == "ROJO" and not p.escalado:
            escalar_plan(p, motivo)
            nuevos.append(p.codigo)
    return nuevos


# ---------------------------------------------------------------- flujo 2: seguimiento y verificación
def ejecutar_verificacion(seguimiento_id: int):
    seg = db.session.get(SeguimientoPlan, seguimiento_id)
    plan = seg.plan
    ev_id = plan.evaluacion_id
    seg.procesamiento = "procesando"
    db.session.commit()
    registrar_traza(ev_id, "orquestador", "fase", "verificacion", "", f"Verificando {plan.codigo} (seguimiento #{seg.id})")
    try:
        # Contención: hecho objetivo que registra el responsable, no lo decide el modelo
        if seg.contencion_ejecutada and not plan.contencion_ejecutada:
            plan.contencion_ejecutada = seg.fecha
            db.session.commit()
        verificador = crear_verificador()
        ctx = Contexto(ev_id, "verificador", {"plan_id": plan.id, "seguimiento_id": seg.id})
        resumen = verificador.ejecutar(ctx, f"Dictamina el seguimiento #{seg.id} del plan {plan.codigo}.")
        db.session.refresh(seg)
        if not seg.estado_resultante:  # el agente no dictaminó el plan: se deja constancia sin cambiar el estado
            seg.estado_anterior = seg.estado_resultante = plan.estado
            if plan.estado == "Abierta" and any(a.estado == "Cerrada" for a in plan.acciones):
                plan.estado = seg.estado_resultante = "En curso"
        seg.dictamen = seg.dictamen or resumen
        seg.procesamiento = "listo"
        db.session.commit()
        revisar_escalamientos(plan.evaluacion)
    except AgenteDetenido as e:
        _error_seguimiento(seguimiento_id, ev_id, str(e))
    except Exception as e:
        log.exception("Fallo de la verificación")
        _error_seguimiento(seguimiento_id, ev_id, f"{type(e).__name__}: {e}")


def _error_seguimiento(seguimiento_id, ev_id, mensaje):
    db.session.rollback()
    seg = db.session.get(SeguimientoPlan, seguimiento_id)
    seg.procesamiento, seg.dictamen = "error", mensaje
    db.session.commit()
    registrar_traza(ev_id, "orquestador", "error", "verificacion", "", mensaje)


def lanzar_en_segundo_plano(app, funcion, *args):
    def _run():
        with app.app_context():
            funcion(*args)
            db.session.remove()

    threading.Thread(target=_run, name=f"remedia-{funcion.__name__}", daemon=True).start()
