"""Reglas deterministas de los skills.

Todo lo que es aritmética o regla objetiva (aplicabilidad de controles, nivel de riesgo, agravantes,
índice de cumplimiento, plazos, reglas de calidad) se calcula aquí, en código, y no lo decide el modelo.
Así el resultado es reproducible y auditable (criterios-clasificacion.md y criterios-acciones.md).
"""
import unicodedata

from .catalogo import COMUNES_ENCARGADO, DOMINIOS
from .models import Control

ESTADOS = {"C", "P", "NC", "NA", "SE"}
BRECHAS = {"P", "NC", "SE"}
NIVELES = ["Bajo", "Medio", "Alto"]
HORIZONTE = {"Alto": "0–3 meses", "Medio": "3–6 meses", "Bajo": "6–12 meses"}
PLAZO_MAX_DIAS = {"Alto": 90, "Medio": 180, "Bajo": 365}
CATEGORIAS_CAUSA = {"Gobierno", "Procedimiento", "Personas", "Tecnología", "Proveedores", "Documentación"}
CAUSAS_PROHIBIDAS = ("error humano", "falta de presupuesto", "presupuesto insuficiente", "falta de recursos")

# Procedimiento interno de la UNSA (Grupo B6): agrega exigencias al skill genérico
PROC_UNSA = "GB6-PRC-NC-01"
PASOS_GB6 = [
    (1, "Detección y registro digital de la NC", "Quien detecta"),
    (2, "Análisis de causa raíz con los 5 porqués", "Dueño del proceso"),
    (3, "Revisión de NC similares y reincidencias", "Dueño del proceso + OSI"),
    (4, "Plan de acción con presupuesto, plazo y RAG", "Dueño del proceso"),
    (5, "Ejecución con evidencia y control multisede", "Ejecutor + enlaces de filiales"),
    (6, "Verificación de eficacia y cierre", "OSI / DPO"),
    (7, "Comunicación y escalamiento a Rectorado si ROJO", "Ejecutor + OSI"),
    (8, "Cambios al SGPI, SoA y tablero GB8", "OSI / DPO"),
]


def es_unsa(ev) -> bool:
    return (getattr(ev, "procedimiento", "") or "") == PROC_UNSA


def siguiente_codigo(ev) -> str:
    """AC-01… por defecto; con prefijo de la organización, p. ej. CAPA-26-004-R01."""
    n = len(ev.planes) + 1
    prefijo = (getattr(ev, "prefijo_capa", "") or "").strip()
    return f"{prefijo}{n:02d}" if prefijo else f"AC-{n:02d}"


def _norm(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode()
    return t.lower()


# ---------------------------------------------------------------- aplicabilidad
def controles_aplicables(org) -> list[Control]:
    todos = Control.query.order_by(Control.id).all()
    if org.rol == "responsable":
        sel = [c for c in todos if c.bloque == "C"]
    elif org.rol == "encargado":
        sel = [c for c in todos if c.bloque == "E" or c.id in COMUNES_ENCARGADO]
    else:
        sel = todos
    orden = "GLDMRSE"
    return sorted(sel, key=lambda c: (orden.index(c.dominio), int(c.id[1:])))


def casillas_esperadas(org) -> list[tuple[str, int | None]]:
    """Pares (control, tratamiento) que deben quedar evaluados. Org -> una vez; Trat -> por tratamiento."""
    trats = [t.id for t in org.tratamientos]
    casillas = []
    for c in controles_aplicables(org):
        if c.ambito == "Trat" and trats:
            casillas.extend((c.id, t) for t in trats)
        else:
            casillas.append((c.id, None))
    return casillas


# ---------------------------------------------------------------- riesgo
def calcular_riesgo(control_id: str, estado: str, impacto: int, probabilidad: int, tratamiento, org):
    """Riesgo = Impacto x Probabilidad (1–3). Alto 6–9, Medio 3–4, Bajo 1–2. Agravantes suben un nivel."""
    if estado not in BRECHAS:
        return None, ""
    puntaje = impacto * probabilidad
    nivel = "Alto" if puntaje >= 6 else "Medio" if puntaje >= 3 else "Bajo"

    agravante = ""
    sensibles = (tratamiento.datos_sensibles if tratamiento
                 else any(t.datos_sensibles for t in org.tratamientos))
    if control_id == "R2" and tratamiento is not None and tratamiento.transferencia_internacional:
        agravante = "Flujo transfronterizo sin garantías"
    elif control_id in ("G6", "L3") and sensibles:
        agravante = f"{control_id} sobre datos sensibles"
    if agravante and nivel != "Alto":
        nivel = NIVELES[NIVELES.index(nivel) + 1]
    return nivel, agravante


# ---------------------------------------------------------------- índice
def indice(resultados) -> tuple[float | None, dict]:
    """(C + 0,5 P) / (total − N/A) × 100, global y por dominio."""
    def calc(rs):
        validos = [r for r in rs if r.estado != "NA"]
        if not validos:
            return None
        puntos = sum(1 for r in validos if r.estado == "C") + 0.5 * sum(1 for r in validos if r.estado == "P")
        return round(puntos / len(validos) * 100, 1)

    por_dom = {}
    for dom, nombre in DOMINIOS.items():
        rs = [r for r in resultados if r.control and r.control.dominio == dom]
        if rs:
            por_dom[dom] = {"nombre": nombre, "indice": calc(rs),
                            "conteo": {e: sum(1 for r in rs if r.estado == e) for e in sorted(ESTADOS)}}
    return calc(resultados), por_dom


def semaforo(valor):
    if valor is None:
        return "gris"
    return "verde" if valor >= 80 else "ambar" if valor >= 50 else "rojo"


def confianza_maxima(org) -> str:
    """Tope de confianza según la evidencia documental cargada (criterios-clasificacion.md §5)."""
    documentales = [e for e in org.evidencias if e.tipo in ("documento", "registro", "captura")]
    if not documentales:
        return "Baja"
    return "Alta" if len(documentales) >= 10 else "Media"


# ---------------------------------------------------------------- reglas de calidad
def validar_resultado(estado, evidencia, justificacion, impacto, probabilidad, recomendacion, responsable):
    """Devuelve lista de errores; vacía = válido. Se aplica en la herramienta antes de guardar."""
    errores = []
    if estado not in ESTADOS:
        errores.append(f"Estado inválido '{estado}'. Use C, P, NC, NA o SE.")
    if estado == "C" and len((evidencia or "").strip()) < 15:
        errores.append("Regla: ningún 'Cumple' sin evidencia descrita. Describa la evidencia o use P/SE.")
    if estado == "C" and "no proporcionad" in _norm(evidencia):
        errores.append("Evidencia 'no proporcionada' no admite 'Cumple'. Use SE o P.")
    if estado == "NA" and len((justificacion or "").strip()) < 10:
        errores.append("N/A exige justificación.")
    if estado in BRECHAS:
        if impacto not in (1, 2, 3) or probabilidad not in (1, 2, 3):
            errores.append("Toda brecha (P, NC, SE) requiere impacto y probabilidad entre 1 y 3.")
        if len((recomendacion or "").strip()) < 15:
            errores.append("Toda brecha requiere una recomendación concreta.")
        if not (responsable or "").strip():
            errores.append("Toda brecha requiere un rol responsable sugerido.")
    return errores


def validar_evaluacion(evaluacion) -> dict:
    org = evaluacion.organizacion
    hechas = {(r.control_id, r.tratamiento_id) for r in evaluacion.resultados}
    esperadas = casillas_esperadas(org)
    faltantes = [{"control": c, "tratamiento_id": t} for c, t in esperadas if (c, t) not in hechas]
    return {"ok": not faltantes, "esperadas": len(esperadas), "evaluadas": len(hechas), "faltantes": faltantes}


def validar_plan_datos(riesgo, causa_categoria, causa, porques, contencion, contencion_dias, acciones,
                       indicador, meta, verificacion_dias, tipo, procedimiento="", nc_similares="", cambios_sgpi=""):
    errores = []
    if procedimiento == PROC_UNSA:
        for i, a in enumerate(acciones or [], 1):
            ppto = a.get("presupuesto_soles")
            if not isinstance(ppto, int) or isinstance(ppto, bool) or ppto < 0:
                errores.append(f"Acción {i}: indique presupuesto_soles como entero ≥ 0 (GB6-PRC-NC-01 paso 4; "
                               "0 si se ejecuta con recursos internos).")
        if tipo == "correctiva" and len((nc_similares or "").strip()) < 15:
            errores.append("GB6-PRC-NC-01 paso 3: registre en nc_similares la revisión de NC similares y "
                           "reincidencias (consulte buscar_nc_similares); si no hay, diga qué revisó.")
        if not (cambios_sgpi or "").strip():
            errores.append("GB6-PRC-NC-01 paso 8: indique en cambios_sgpi qué documentos del SGPI se actualizan "
                           "(procedimiento, SoA, tablero GB8…) o 'Ninguno: motivo'.")
    if tipo == "correctiva":
        if causa_categoria not in CATEGORIAS_CAUSA:
            errores.append(f"Categoría de causa inválida. Use una de: {', '.join(sorted(CATEGORIAS_CAUSA))}.")
        if any(p in _norm(causa) for p in CAUSAS_PROHIBIDAS):
            errores.append("'Error humano' o 'falta de presupuesto' no son causa raíz: siga preguntando por qué.")
        if not (3 <= len(porques or []) <= 5):
            errores.append("Aplique entre 3 y 5 porqués.")
        if not (contencion or "").strip():
            errores.append("Indique la contención o 'No requiere' con el motivo.")
        if contencion_dias is not None and contencion_dias > 7:
            errores.append("La contención debe ejecutarse en ≤ 7 días.")
    if not (1 <= len(acciones or []) <= 4):
        errores.append("Defina entre 1 y 4 acciones.")
    tope = PLAZO_MAX_DIAS.get(riesgo, 365)
    for i, a in enumerate(acciones or [], 1):
        if not a.get("responsable") or "," in a.get("responsable", "") or _norm(a.get("responsable")) in ("todos", "todas"):
            errores.append(f"Acción {i}: un solo rol responsable.")
        if not isinstance(a.get("plazo_dias"), int) or not (1 <= a["plazo_dias"] <= tope):
            errores.append(f"Acción {i}: plazo en días entre 1 y {tope} (riesgo {riesgo}).")
        if not (a.get("evidencia_cierre") or "").strip():
            errores.append(f"Acción {i}: falta evidencia de cierre.")
    if not (indicador or "").strip() or not (meta or "").strip():
        errores.append("Defina indicador y meta de eficacia.")
    if verificacion_dias is None or not (30 <= verificacion_dias <= 90):
        errores.append("La verificación de eficacia va de 30 a 90 días después del cierre.")
    return errores


def validar_cobertura_plan(evaluacion) -> dict:
    sin_plan, sin_verificacion = [], []
    for r in evaluacion.resultados:
        tipos = {p.tipo for p in r.planes}
        if r.estado in ("NC", "P") and "correctiva" not in tipos:
            sin_plan.append(r.codigo)
        if r.estado == "SE" and not tipos:
            sin_verificacion.append(r.codigo)
    return {"ok": not sin_plan and not sin_verificacion,
            "brechas_sin_plan": sin_plan, "se_sin_verificacion": sin_verificacion}


# ---------------------------------------------------------------- tablero de seguimiento (criterios-acciones §4)
def fecha_limite(plan, accion):
    from datetime import date, timedelta
    inicio = plan.evaluacion.fecha_inicio or date.today()
    return inicio + timedelta(days=accion.plazo_dias)


def plan_vencido(plan, hoy=None) -> bool:
    from datetime import date
    hoy = hoy or date.today()
    if plan.estado in ("Cerrada", "Eficaz"):
        return False
    return any(a.estado != "Cerrada" and fecha_limite(plan, a) < hoy for a in plan.acciones)


def rag_plan(plan, hoy=None) -> tuple[str, str]:
    """Semáforo de GB6-REG-CAPA-01: VERDE = eficacia verificada; ÁMBAR = en curso dentro del plazo;
    ROJO = vencida, contención fuera de plazo, verificación de eficacia vencida o no eficaz."""
    from datetime import date, timedelta
    hoy = hoy or date.today()
    if plan.estado == "Eficaz":
        return "VERDE", "Eficacia verificada"
    if plan.estado == "No eficaz":
        return "ROJO", "Medición sin alcanzar la meta: requiere replanteamiento"
    if plan_vencido(plan, hoy):
        return "ROJO", "Acciones con plazo vencido"
    inicio = plan.evaluacion.fecha_inicio or hoy
    if plan.contencion_dias and not plan.contencion_ejecutada and inicio + timedelta(days=plan.contencion_dias) < hoy:
        return "ROJO", "Contención fuera de plazo"
    if (plan.estado == "Cerrada" and plan.fecha_cierre and plan.verificacion_dias
            and plan.fecha_cierre + timedelta(days=plan.verificacion_dias) < hoy):
        return "ROJO", "Verificación de eficacia vencida"
    return "ÁMBAR", "En curso dentro del plazo" if plan.estado != "Cerrada" else "Cerrada, eficacia por verificar"


def presupuesto_plan(plan) -> int:
    return sum(a.presupuesto or 0 for a in plan.acciones)


def tablero(ev, hoy=None) -> dict:
    from datetime import date, timedelta
    hoy = hoy or date.today()
    planes = list(ev.planes)
    total = len(planes)
    cerrados = sum(p.estado in ("Cerrada", "Eficaz") for p in planes)
    verificados = [p for p in planes if p.estado in ("Eficaz", "No eficaz")]
    eficaces = sum(p.estado == "Eficaz" for p in verificados)
    requeridas = [p for p in planes if p.contencion_dias]
    inicio = ev.fecha_inicio or hoy
    a_tiempo = sum(1 for p in requeridas if p.contencion_ejecutada
                   and p.contencion_ejecutada <= inicio + timedelta(days=p.contencion_dias))

    # Reincidencia: controles con plan Eficaz en ciclos anteriores que reaparecen como brecha en este ciclo
    previos = set()
    for otro in ev.organizacion.evaluaciones:
        if otro.id < ev.id:
            for p in otro.planes:
                if p.estado == "Eficaz":
                    for b in p.brechas:
                        previos.update(c.strip() for c in b.controles.split(",") if c.strip())
    actuales = {c.strip() for r in ev.resultados if r.estado in BRECHAS for c in r.controles.split(",") if c.strip()}
    reincidentes = sorted(previos & actuales) + [f"{p.codigo} ← {p.reincidencia_de}" for p in planes
                                                 if getattr(p, "reincidencia_de", "")]
    semaforo_rag = {"ROJO": 0, "ÁMBAR": 0, "VERDE": 0}
    for p in planes:
        semaforo_rag[rag_plan(p, hoy)[0]] += 1

    categorias, por_estado = {}, {e: 0 for e in ("Abierta", "En curso", "Cerrada", "Eficaz", "No eficaz")}
    for p in planes:
        if p.tipo == "correctiva" and p.causa_categoria:
            categorias[p.causa_categoria] = categorias.get(p.causa_categoria, 0) + 1
        por_estado[p.estado] = por_estado.get(p.estado, 0) + 1

    return {
        "total": total,
        "avance": round(cerrados / total * 100) if total else None,
        "eficacia": round(eficaces / len(verificados) * 100) if verificados else None,
        "vencidas": [p.codigo for p in planes if plan_vencido(p, hoy)],
        "contencion_a_tiempo": round(a_tiempo / len(requeridas) * 100) if requeridas else None,
        "contenciones": {"requeridas": len(requeridas), "a_tiempo": a_tiempo},
        "reincidencia": reincidentes,
        "categorias": dict(sorted(categorias.items(), key=lambda x: -x[1])),
        "por_estado": por_estado,
        "por_riesgo": {n: sum(p.riesgo == n for p in planes) for n in ("Alto", "Medio", "Bajo")},
        "rag": semaforo_rag,
        "presupuesto": sum(presupuesto_plan(p) for p in planes),
        "escaladas": [p.codigo for p in planes if getattr(p, "escalado", None)],
        "por_escalar": [p.codigo for p in planes if rag_plan(p, hoy)[0] == "ROJO" and not getattr(p, "escalado", None)],
        "procedimiento": getattr(ev, "procedimiento", "") or "",
    }
