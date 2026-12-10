"""Herramientas que los agentes pueden invocar. Cada una valida sus entradas con las reglas
deterministas de `calculos.py` antes de escribir en la base de datos: el modelo propone, el código dispone."""
from flask import current_app

from .. import calculos
from ..extensions import db
from datetime import date, timedelta

from ..models import Accion, Control, Evaluacion, PlanAccion, ResultadoControl, SeguimientoPlan, Tratamiento
from .motor import Contexto, Herramienta

# Archivos de los skills que el agente puede leer bajo demanda (divulgación progresiva)
REFERENCIAS = {
    "matriz-controles": "evaluacion-pims/referencias/matriz-controles.md",
    "criterios-clasificacion": "evaluacion-pims/referencias/criterios-clasificacion.md",
    "ley29733-articulos": "evaluacion-pims/referencias/ley29733-articulos.md",
    "iso27701-controles": "evaluacion-pims/referencias/iso27701-controles.md",
    "cuestionario-contexto": "evaluacion-pims/referencias/cuestionario-contexto.md",
    "criterios-acciones": "acciones-correctivas/referencias/criterios-acciones.md",
}


def _ev(ctx: Contexto) -> Evaluacion:
    return db.session.get(Evaluacion, ctx.evaluacion_id)


def _error(msg, **extra):
    return {"error": True, "mensaje": msg, **extra}


# ======================================================================= comunes
def consultar_referencia(ctx, archivo: str):
    ruta = REFERENCIAS.get(archivo)
    if not ruta:
        return _error(f"Referencia desconocida. Opciones: {', '.join(REFERENCIAS)}")
    return {"archivo": archivo, "contenido": (current_app.config["SKILLS_DIR"] / ruta).read_text(encoding="utf-8")}


H_REFERENCIA = Herramienta(
    "consultar_referencia",
    "Lee un archivo de referencia del skill (matriz, criterios, artículos de la Ley 29733, controles ISO/IEC 27701). "
    "Úsalo cuando necesites el texto exacto de un criterio o una referencia normativa.",
    {"type": "object", "properties": {"archivo": {"type": "string", "enum": list(REFERENCIAS)}},
     "required": ["archivo"]},
    consultar_referencia,
)


# ======================================================================= evaluador
def obtener_contexto(ctx):
    org = _ev(ctx).organizacion
    return {
        "organizacion": org.to_dict(),
        "tratamientos": [t.to_dict() for t in org.tratamientos],
        "evidencias": [e.to_dict() for e in org.evidencias],
        "confianza_maxima_permitida": calculos.confianza_maxima(org),
    }


def listar_controles_aplicables(ctx):
    org = _ev(ctx).organizacion
    controles = calculos.controles_aplicables(org)
    return {
        "rol": org.rol,
        "controles": [c.to_dict() for c in controles],
        "casillas_a_evaluar": len(calculos.casillas_esperadas(org)),
        "nota": "Controles 'Org' se evalúan una vez (tratamiento_id = null); controles 'Trat' una vez por "
                "cada tratamiento del inventario.",
    }


def registrar_resultados(ctx, resultados: list):
    ev = _ev(ctx)
    org = ev.organizacion
    aplicables = {c.id for c in calculos.controles_aplicables(org)}
    trats = {t.id: t for t in org.tratamientos}
    respuesta = []
    for item in resultados:
        cid = str(item.get("control_id", "")).upper()
        tid = item.get("tratamiento_id") or None  # 0 / ausente = control organizacional
        estado = str(item.get("estado", "")).upper().replace("N/A", "NA")
        imp, prob = item.get("impacto") or None, item.get("probabilidad") or None
        etiqueta = f"{cid}/{tid if tid else 'Org'}"

        control = db.session.get(Control, cid)
        if control is None or cid not in aplicables:
            respuesta.append({"casilla": etiqueta, "ok": False, "errores": ["Control no aplicable al rol."]})
            continue
        if control.ambito == "Trat" and trats and tid not in trats:
            respuesta.append({"casilla": etiqueta, "ok": False,
                              "errores": [f"{cid} es por tratamiento: indique un tratamiento_id válido."]})
            continue
        if control.ambito == "Org":
            tid = None
        errores = calculos.validar_resultado(estado, item.get("evidencia"), item.get("justificacion"), imp, prob,
                                             item.get("recomendacion"), item.get("responsable"))
        if errores:
            respuesta.append({"casilla": etiqueta, "ok": False, "errores": errores})
            continue

        trat = trats.get(tid) if tid else None
        riesgo, agravante = calculos.calcular_riesgo(cid, estado, imp or 0, prob or 0, trat, org)
        r = ResultadoControl.query.filter_by(evaluacion_id=ev.id, control_id=cid, tratamiento_id=tid).first()
        if r is None:
            r = ResultadoControl(evaluacion_id=ev.id, control_id=cid, tratamiento_id=tid)
            db.session.add(r)
        r.estado = estado
        r.evidencia = item.get("evidencia") or "No proporcionada"
        r.hallazgo = item.get("hallazgo") or ""
        r.justificacion = item.get("justificacion") or ""
        es_brecha = estado in calculos.BRECHAS
        r.impacto, r.probabilidad = (imp, prob) if es_brecha else (None, None)
        r.riesgo, r.agravante = riesgo, agravante
        r.recomendacion = item.get("recomendacion") or "" if es_brecha else ""
        r.responsable = item.get("responsable") or "" if es_brecha else ""
        r.horizonte = calculos.HORIZONTE.get(riesgo, "")
        db.session.flush()
        respuesta.append({"casilla": etiqueta, "ok": True, "codigo": r.codigo, "riesgo": riesgo,
                          "agravante": agravante or None})
    db.session.commit()
    prog = calculos.validar_evaluacion(ev)
    return {"resultados": respuesta, "progreso": f"{prog['evaluadas']}/{prog['esperadas']} casillas evaluadas"}


def ver_progreso(ctx):
    ev = _ev(ctx)
    v = calculos.validar_evaluacion(ev)
    trats = {t.id: t.nombre for t in ev.organizacion.tratamientos}
    v["faltantes"] = [{**f, "tratamiento": trats.get(f["tratamiento_id"], "Organización")}
                      for f in v["faltantes"][:80]]
    return v


def finalizar_evaluacion(ctx, resumen: str, confianza: str, limitaciones: str):
    ev = _ev(ctx)
    v = calculos.validar_evaluacion(ev)
    if not v["ok"]:
        return _error(f"Faltan {len(v['faltantes'])} casillas por evaluar. Use ver_progreso.")
    tope = calculos.confianza_maxima(ev.organizacion)
    orden = ["Baja", "Media", "Alta"]
    if confianza not in orden:
        return _error("Confianza debe ser Alta, Media o Baja.")
    ev.confianza = min(confianza, tope, key=orden.index)
    ev.resumen, ev.limitaciones = resumen, limitaciones
    db.session.commit()
    return {"ok": True, "confianza_registrada": ev.confianza}


_ITEM_RESULTADO = {
    "type": "object",
    "properties": {
        "control_id": {"type": "string", "description": "ID de la matriz, p. ej. G1, L3, S2"},
        "tratamiento_id": {"type": ["integer", "null"], "description": "ID del tratamiento; null (o 0) para controles Org"},
        "estado": {"type": "string", "enum": ["C", "P", "NC", "NA", "SE"]},
        "evidencia": {"type": "string", "description": "Evidencia observada o 'No proporcionada'"},
        "hallazgo": {"type": "string"},
        "justificacion": {"type": "string", "description": "Obligatoria para NA; razón de la clasificación"},
        "impacto": {"type": ["integer", "null"], "description": "1–3, obligatorio si P/NC/SE"},
        "probabilidad": {"type": ["integer", "null"], "description": "1–3, obligatorio si P/NC/SE"},
        "recomendacion": {"type": "string", "description": "Acción concreta (entregable), obligatoria si brecha"},
        "responsable": {"type": "string", "description": "Rol sugerido, obligatorio si brecha"},
    },
    "required": ["control_id", "tratamiento_id", "estado", "evidencia", "hallazgo"],
}

HERRAMIENTAS_EVALUADOR = [
    Herramienta("obtener_contexto",
                "Devuelve la organización, su inventario de tratamientos y las evidencias cargadas.",
                {"type": "object", "properties": {}}, obtener_contexto),
    Herramienta("listar_controles_aplicables",
                "Devuelve los controles de la matriz unificada que aplican según el rol de la organización.",
                {"type": "object", "properties": {}}, listar_controles_aplicables),
    Herramienta("registrar_resultados",
                "Registra en lote la clasificación de controles (máx. ~25 por llamada). El sistema calcula el "
                "riesgo, aplica agravantes y el horizonte; rechaza las casillas que incumplen las reglas de calidad.",
                {"type": "object", "properties": {"resultados": {"type": "array", "items": _ITEM_RESULTADO}},
                 "required": ["resultados"]},
                registrar_resultados),
    Herramienta("ver_progreso", "Muestra cuántas casillas faltan y cuáles.",
                {"type": "object", "properties": {}}, ver_progreso),
    Herramienta("finalizar_evaluacion",
                "Cierra la evaluación con el resumen ejecutivo, el nivel de confianza y las limitaciones/supuestos.",
                {"type": "object", "properties": {
                    "resumen": {"type": "string"},
                    "confianza": {"type": "string", "enum": ["Alta", "Media", "Baja"]},
                    "limitaciones": {"type": "string"}},
                 "required": ["resumen", "confianza", "limitaciones"]},
                finalizar_evaluacion),
    H_REFERENCIA,
]


# ======================================================================= remediador
def listar_brechas(ctx):
    ev = _ev(ctx)
    orden = {"Alto": 0, "Medio": 1, "Bajo": 2}
    brechas = sorted((r for r in ev.resultados if r.estado in calculos.BRECHAS),
                     key=lambda r: (orden.get(r.riesgo, 3), r.control_id))
    procedimiento = None
    if calculos.es_unsa(ev):
        procedimiento = {
            "codigo": calculos.PROC_UNSA, "pasos": [f"{n}. {t} ({r})" for n, t, r in calculos.PASOS_GB6],
            "exige": ["presupuesto_soles en cada acción (paso 4)",
                      "nc_similares: revisión de NC similares y reincidencias con buscar_nc_similares (paso 3)",
                      "reincidencia_de: código de la CAPA anterior si la NC reincide (paso 3)",
                      "cambios_sgpi: documentos del SGPI a actualizar (paso 8)"],
            "codigo_planes": f"{ev.prefijo_capa or 'AC-'}01, {ev.prefijo_capa or 'AC-'}02…"}
    return {"organizacion": ev.organizacion.to_dict(), "indice_global": ev.indice_global,
            "procedimiento_interno": procedimiento,
            "origen": ev.origen, "informe_origen": ev.informe_origen,
            "fecha_inicio": str(ev.fecha_inicio),
            "brechas": [{"codigo": r.codigo, "controles": r.controles,
                         "control_nombre": r.control.nombre if r.control else "",
                         "tratamiento": r.ambito_txt,
                         "datos_sensibles": bool(r.tratamiento and r.tratamiento.datos_sensibles),
                         "estado": r.estado, "riesgo": r.riesgo, "agravante": r.agravante,
                         "hallazgo": r.hallazgo, "recomendacion": r.recomendacion,
                         "responsable": r.responsable, "plazo": r.horizonte, "iso": r.ref_iso, "ley": r.ref_ley,
                         "planes_existentes": [p.codigo for p in r.planes]}
                        for r in brechas]}


def crear_plan(ctx, tipo: str, titulo: str, brechas: list, acciones: list, indicador: str, meta: str,
               verificacion_dias: int, metodo: str = "", causa_categoria: str = "", causa: str = "",
               porques: list | None = None, contencion: str = "", contencion_dias: int | None = None,
               dependencias: str = "", nc_similares: str = "", reincidencia_de: str = "", cambios_sgpi: str = ""):
    ev = _ev(ctx)
    codigos = {r.codigo: r for r in ev.resultados}
    sel = [codigos[c] for c in brechas if c in codigos]
    desconocidas = [c for c in brechas if c not in codigos]
    if desconocidas or not sel:
        return _error(f"Brechas desconocidas: {desconocidas or 'ninguna indicada'}")
    if tipo == "correctiva" and any(r.estado not in ("NC", "P") for r in sel):
        return _error("Un plan correctivo solo agrupa brechas NC o P. Las SE van en planes de 'verificacion'.")
    if tipo == "verificacion" and any(r.estado != "SE" for r in sel):
        return _error("Un plan de verificación solo agrupa brechas SE.")

    orden = {"Alto": 0, "Medio": 1, "Bajo": 2}
    riesgo = min((r.riesgo for r in sel if r.riesgo), key=lambda x: orden[x], default="Bajo")
    errores = calculos.validar_plan_datos(riesgo, causa_categoria, causa, porques, contencion, contencion_dias,
                                          acciones, indicador, meta, verificacion_dias, tipo, ev.procedimiento or "",
                                          nc_similares, cambios_sgpi)
    if errores:
        return _error("El plan no cumple las reglas de calidad.", errores=errores, riesgo_calculado=riesgo)

    plan = PlanAccion(evaluacion_id=ev.id, codigo=calculos.siguiente_codigo(ev), tipo=tipo, titulo=titulo,
                      riesgo=riesgo, causa_categoria=causa_categoria or None, causa=causa, porques=porques or [],
                      contencion=contencion, contencion_dias=contencion_dias, indicador=indicador, meta=meta,
                      metodo=metodo, verificacion_dias=verificacion_dias, dependencias=dependencias,
                      nc_similares=nc_similares, reincidencia_de=(reincidencia_de or "")[:60],
                      cambios_sgpi=cambios_sgpi)
    plan.brechas = sel
    for a in acciones:
        plan.acciones.append(Accion(descripcion=a["descripcion"], responsable=a["responsable"],
                                    plazo_dias=a["plazo_dias"], evidencia_cierre=a["evidencia_cierre"],
                                    presupuesto=a.get("presupuesto_soles")))
    db.session.add(plan)
    db.session.commit()
    cob = calculos.validar_cobertura_plan(ev)
    return {"ok": True, "codigo": plan.codigo, "riesgo": riesgo,
            "rag": calculos.rag_plan(plan)[0], "presupuesto_soles": calculos.presupuesto_plan(plan),
            "pendientes": {"sin_plan": cob["brechas_sin_plan"], "se_sin_verificacion": cob["se_sin_verificacion"]}}


def buscar_nc_similares(ctx, consulta: str):
    """Paso 3 de GB6-PRC-NC-01: busca NC/CAPAs anteriores parecidas en los registros de la base documental."""
    from .. import conocimiento
    kb = conocimiento.base()
    registros = ("GB6-REG", "GB6-INF-EFI", "GB6-FOR", "GB6-PLN", "audits_", "incidents_", "GB4-REG-INC")
    hallados = [r for r in kb.buscar(consulta, 12) if r["documento"].startswith(registros)][:6]
    capas = kb.consultar_capas(texto=consulta)["capas"][:6] if kb.capas else []
    historico = [m for m in kb.capas.get("muestra_eficacia", [])
                 if any(t in calculos._norm(f"{m['tema']} {m['observacion']}") for t in calculos._norm(consulta).split()
                        if len(t) > 4)]
    return {"planes_remedia_anteriores": _planes_anteriores(ctx, consulta),
            "fragmentos": [{"documento": h["documento"], "fragmento": h["fragmento"][:600]} for h in hallados],
            "capas_bitacora": [{k: c[k] for k in ("capa", "hallazgo", "accion", "causa_registrada", "estado", "vinculo")}
                               for c in capas],
            "capas_cerradas_verificadas": historico,
            "nota": "Si una CAPA anterior (de la bitácora o un plan de Remedia de otro ciclo) trató el mismo problema, "
                    "la NC es una reincidencia: indique su código en reincidencia_de y explique en nc_similares por qué "
                    "la acción anterior no eliminó la causa."}


def _planes_anteriores(ctx, consulta: str, limite: int = 5) -> list[dict]:
    """Planes de Remedia de OTROS ciclos de la misma organización que comparten términos con la consulta."""
    ev = _ev(ctx) if ctx.evaluacion_id else None
    terminos = {t for t in calculos._norm(consulta).split() if len(t) > 3}
    if not terminos:
        return []
    q = PlanAccion.query.join(Evaluacion).filter(PlanAccion.evaluacion_id != (ev.id if ev else 0))
    if ev:
        q = q.filter(Evaluacion.organizacion_id == ev.organizacion_id)
    puntuados = []
    for p in q.all():
        texto = calculos._norm(" ".join([p.titulo or "", p.causa or "", " ".join(b.hallazgo or "" for b in p.brechas)]))
        n = sum(1 for t in terminos if t in texto)
        if n:
            puntuados.append((n, p))
    puntuados.sort(key=lambda x: (-x[0], -x[1].id))
    return [{"codigo": p.codigo, "ciclo": p.evaluacion_id, "origen": p.evaluacion.informe_origen, "titulo": p.titulo,
             "hallazgos": [f"{b.codigo}: {(b.hallazgo or '')[:150]}" for b in p.brechas], "causa": p.causa,
             "estado": p.estado, "semaforo_rag": calculos.rag_plan(p)[0], "dictamen": p.dictamen,
             "coincidencias": n} for n, p in puntuados[:limite]]


def ver_cobertura(ctx):
    return calculos.validar_cobertura_plan(_ev(ctx))


def finalizar_plan(ctx, resumen: str):
    ev = _ev(ctx)
    cob = calculos.validar_cobertura_plan(ev)
    if not cob["ok"]:
        return _error("Aún hay brechas sin plan.", **cob)
    ev.resumen_plan = resumen
    db.session.commit()
    return {"ok": True, "planes": len(ev.planes)}


_ACCION = {"type": "object", "properties": {
    "descripcion": {"type": "string", "description": "Entregable verificable"},
    "responsable": {"type": "string", "description": "Un solo rol"},
    "plazo_dias": {"type": "integer", "description": "Días desde el inicio del plan"},
    "evidencia_cierre": {"type": "string"},
    "presupuesto_soles": {"type": "integer", "description": "Costo estimado en soles (0 = recursos internos). "
                                                             "Obligatorio con el procedimiento GB6-PRC-NC-01"}},
    "required": ["descripcion", "responsable", "plazo_dias", "evidencia_cierre"]}

HERRAMIENTAS_REMEDIADOR = [
    Herramienta("listar_brechas", "Lista las brechas (NC, P, SE) de la evaluación ordenadas por riesgo.",
                {"type": "object", "properties": {}}, listar_brechas),
    Herramienta("crear_plan",
                "Crea un plan AC-xx. tipo='correctiva' para brechas NC/P (exige causa raíz con 3–5 porqués, "
                "contención y 1–4 acciones); tipo='verificacion' para brechas SE (acciones para recopilar evidencia "
                "y reevaluar). El sistema calcula el riesgo del plan y valida plazos.",
                {"type": "object", "properties": {
                    "tipo": {"type": "string", "enum": ["correctiva", "verificacion"]},
                    "titulo": {"type": "string"},
                    "brechas": {"type": "array", "items": {"type": "string"}, "description": "Códigos B#"},
                    "causa_categoria": {"type": "string", "enum": sorted(calculos.CATEGORIAS_CAUSA)},
                    "causa": {"type": "string"},
                    "porques": {"type": "array", "items": {"type": "string"}},
                    "contencion": {"type": "string", "description": "Acción ≤7 días o 'No requiere: motivo'"},
                    "contencion_dias": {"type": ["integer", "null"]},
                    "acciones": {"type": "array", "items": _ACCION},
                    "indicador": {"type": "string"}, "meta": {"type": "string"}, "metodo": {"type": "string"},
                    "verificacion_dias": {"type": "integer", "description": "30–90 días después del cierre"},
                    "dependencias": {"type": "string", "description": "p. ej. 'AC-01'"},
                    "nc_similares": {"type": "string", "description": "Paso 3 GB6: NC/CAPAs anteriores revisadas y "
                                                                       "conclusión"},
                    "reincidencia_de": {"type": "string", "description": "Código de la CAPA anterior si reincide"},
                    "cambios_sgpi": {"type": "string", "description": "Paso 8 GB6: documentos del SGPI a actualizar"}},
                 "required": ["tipo", "titulo", "brechas", "acciones", "indicador", "meta", "verificacion_dias"]},
                crear_plan),
    Herramienta("buscar_nc_similares",
                "Paso 3 de GB6-PRC-NC-01: busca no conformidades y CAPAs anteriores parecidas (bitácora, histórico, "
                "muestreo de eficacia, incidentes y auditorías) para detectar reincidencias.",
                {"type": "object", "properties": {"consulta": {"type": "string",
                                                               "description": "Tema de la NC, p. ej. 'cuentas genéricas tesorería'"}},
                 "required": ["consulta"]}, buscar_nc_similares),
    Herramienta("ver_cobertura", "Indica qué brechas aún no tienen plan.",
                {"type": "object", "properties": {}}, ver_cobertura),
    Herramienta("finalizar_plan", "Cierra el plan con un resumen (causas más frecuentes, dependencia crítica).",
                {"type": "object", "properties": {"resumen": {"type": "string"}}, "required": ["resumen"]},
                finalizar_plan),
    H_REFERENCIA,
]


# ======================================================================= verificador (seguimiento)
ESTADOS_PLAN = ["Abierta", "En curso", "Cerrada", "Eficaz", "No eficaz"]


def _plan(ctx) -> PlanAccion:
    return db.session.get(PlanAccion, ctx.datos["plan_id"])


def _seguimiento(ctx) -> SeguimientoPlan:
    return db.session.get(SeguimientoPlan, ctx.datos["seguimiento_id"])


def ver_plan(ctx):
    p, seg = _plan(ctx), _seguimiento(ctx)
    inicio = p.evaluacion.fecha_inicio or date.today()
    return {
        "codigo": p.codigo, "tipo": p.tipo, "titulo": p.titulo, "riesgo": p.riesgo, "estado_actual": p.estado,
        "semaforo_rag": calculos.rag_plan(p)[0], "procedimiento": p.evaluacion.procedimiento or None,
        "version": p.version, "fecha_inicio_plan": str(inicio), "hoy": str(date.today()),
        "brechas": [{"codigo": b.codigo, "controles": b.controles, "hallazgo": b.hallazgo} for b in p.brechas],
        "causa_raiz": {"categoria": p.causa_categoria, "causa": p.causa, "porques": p.porques},
        "contencion": {"accion": p.contencion, "plazo_dias": p.contencion_dias,
                       "ejecutada": str(p.contencion_ejecutada) if p.contencion_ejecutada else None},
        "acciones": [{"id": a.id, "descripcion": a.descripcion, "responsable": a.responsable,
                      "fecha_limite": str(inicio + timedelta(days=a.plazo_dias)), "estado": a.estado,
                      "evidencia_esperada": a.evidencia_cierre, "evidencia_aceptada": a.evidencia_presentada}
                     for a in p.acciones],
        "eficacia": {"indicador": p.indicador, "meta": p.meta, "metodo": p.metodo,
                     "verificar_dias_tras_cierre": p.verificacion_dias,
                     "fecha_cierre": str(p.fecha_cierre) if p.fecha_cierre else None},
        "seguimiento_a_dictaminar": {
            "fecha": str(seg.fecha), "contencion_ejecutada": seg.contencion_ejecutada,
            "evidencias_por_accion": seg.evidencias, "medicion_indicador": seg.medicion or None,
            "comentario": seg.comentario},
        "versiones_anteriores": p.historial or [],
    }


def dictaminar_acciones(ctx, dictamenes: list):
    p, seg = _plan(ctx), _seguimiento(ctx)
    acciones = {a.id: a for a in p.acciones}
    respuesta = []
    for d in dictamenes:
        a = acciones.get(d.get("accion_id"))
        if a is None:
            respuesta.append({"accion_id": d.get("accion_id"), "ok": False, "error": "No pertenece al plan"})
            continue
        evid = (seg.evidencias or {}).get(str(a.id), "").strip()
        if d.get("aceptada") and not evid:
            respuesta.append({"accion_id": a.id, "ok": False,
                              "error": "No se puede aceptar: el responsable no presentó evidencia para esta acción."})
            continue
        if d.get("aceptada"):
            a.estado, a.evidencia_presentada, a.fecha_cierre = "Cerrada", evid, seg.fecha
        respuesta.append({"accion_id": a.id, "ok": True, "estado": a.estado, "motivo": d.get("motivo", "")})
    db.session.commit()
    return {"resultados": respuesta, "acciones_abiertas": [a.id for a in p.acciones if a.estado != "Cerrada"]}


def dictaminar_plan(ctx, estado: str, fundamento: str):
    p, seg = _plan(ctx), _seguimiento(ctx)
    if estado not in ESTADOS_PLAN[1:]:
        return _error("Estado inválido. Use En curso, Cerrada, Eficaz o No eficaz.")
    abiertas = [a.id for a in p.acciones if a.estado != "Cerrada"]
    if estado in ("Cerrada", "Eficaz", "No eficaz") and abiertas:
        return _error(f"Regla: un plan no puede pasar a {estado} con acciones sin evidencia aceptada: {abiertas}.")
    if estado in ("Eficaz", "No eficaz") and not (seg.medicion or "").strip():
        return _error("Regla: la eficacia solo se dictamina con una medición del indicador. Sin medición, "
                      "el plan queda como Cerrada (pendiente de verificación).")
    if len((fundamento or "").strip()) < 20:
        return _error("Fundamente el dictamen comparando la evidencia y la medición con la meta.")
    seg.estado_anterior = p.estado
    p.estado, p.dictamen = estado, fundamento
    if estado == "Cerrada" and not p.fecha_cierre:
        p.fecha_cierre = seg.fecha
    if estado in ("Eficaz", "No eficaz"):
        p.fecha_cierre = p.fecha_cierre or seg.fecha
        p.fecha_eficacia, p.medicion = seg.fecha, seg.medicion
    seg.estado_resultante, seg.dictamen = estado, fundamento
    db.session.commit()
    if calculos.es_unsa(p.evaluacion) and calculos.rag_plan(p)[0] == "ROJO" and not p.escalado:
        from .orquestador import escalar_plan
        escalar_plan(p, calculos.rag_plan(p)[1])
    siguiente = ("Replantee el análisis con replantear_plan (cl. 10.2: repetir el análisis de causa)."
                 if estado == "No eficaz" else "Dictamen registrado.")
    return {"ok": True, "estado": estado, "siguiente_paso": siguiente}


def replantear_plan(ctx, causa_categoria: str, causa: str, porques: list, contencion: str, acciones: list,
                    indicador: str, meta: str, verificacion_dias: int, metodo: str = "",
                    contencion_dias: int | None = None):
    p = _plan(ctx)
    if p.estado != "No eficaz":
        return _error("Solo se replantea un plan dictaminado como No eficaz.")
    errores = calculos.validar_plan_datos(p.riesgo, causa_categoria, causa, porques, contencion, contencion_dias,
                                          acciones, indicador, meta, verificacion_dias, "correctiva",
                                          p.evaluacion.procedimiento or "",
                                          p.nc_similares or f"Reincidencia interna: versión {p.version} no eficaz",
                                          p.cambios_sgpi or "Ninguno")
    if calculos._norm(causa).strip() == calculos._norm(p.causa).strip():
        errores.append("La nueva causa raíz no puede ser idéntica a la anterior: esa acción ya demostró no ser eficaz.")
    if errores:
        return _error("El replanteamiento no cumple las reglas de calidad.", errores=errores)
    hoy = date.today()
    inicio = p.evaluacion.fecha_inicio or hoy
    desfase = max((hoy - inicio).days, 0)  # los nuevos plazos cuentan desde hoy
    p.historial = (p.historial or []) + [{
        "version": p.version, "causa_categoria": p.causa_categoria, "causa": p.causa, "porques": p.porques,
        "acciones": [a.descripcion for a in p.acciones], "indicador": p.indicador, "meta": p.meta,
        "medicion": p.medicion, "dictamen": p.dictamen, "fecha": str(p.fecha_eficacia)}]
    p.version += 1
    p.causa_categoria, p.causa, p.porques = causa_categoria, causa, porques
    p.contencion, p.contencion_dias, p.contencion_ejecutada = contencion, contencion_dias, None
    p.indicador, p.meta, p.metodo, p.verificacion_dias = indicador, meta, metodo, verificacion_dias
    p.fecha_cierre = p.fecha_eficacia = None
    p.medicion = ""
    p.estado = "Abierta"
    p.acciones.clear()
    for a in acciones:
        p.acciones.append(Accion(descripcion=a["descripcion"], responsable=a["responsable"],
                                 plazo_dias=a["plazo_dias"] + desfase, evidencia_cierre=a["evidencia_cierre"],
                                 presupuesto=a.get("presupuesto_soles")))
    db.session.commit()
    return {"ok": True, "codigo": p.codigo, "version": p.version, "estado": p.estado}


HERRAMIENTAS_VERIFICADOR = [
    Herramienta("ver_plan", "Devuelve el plan, sus acciones con fecha límite y el seguimiento que debe dictaminar.",
                {"type": "object", "properties": {}}, ver_plan),
    Herramienta("dictaminar_acciones",
                "Acepta o rechaza la evidencia presentada para cada acción. Aceptar cierra la acción. "
                "Rechace si la evidencia no prueba el entregable esperado.",
                {"type": "object", "properties": {"dictamenes": {"type": "array", "items": {
                    "type": "object", "properties": {
                        "accion_id": {"type": "integer"}, "aceptada": {"type": "boolean"},
                        "motivo": {"type": "string"}},
                    "required": ["accion_id", "aceptada", "motivo"]}}},
                 "required": ["dictamenes"]},
                dictaminar_acciones),
    Herramienta("dictaminar_plan",
                "Fija el nuevo estado del plan: En curso, Cerrada (todas las acciones con evidencia), Eficaz o "
                "No eficaz (requieren medición del indicador comparada con la meta).",
                {"type": "object", "properties": {
                    "estado": {"type": "string", "enum": ESTADOS_PLAN[1:]},
                    "fundamento": {"type": "string"}},
                 "required": ["estado", "fundamento"]},
                dictaminar_plan),
    Herramienta("replantear_plan",
                "Solo tras 'No eficaz': nuevo análisis de causa raíz (distinta a la anterior) y nuevas acciones. "
                "Los plazos se cuentan desde hoy.",
                {"type": "object", "properties": {
                    "causa_categoria": {"type": "string", "enum": sorted(calculos.CATEGORIAS_CAUSA)},
                    "causa": {"type": "string"},
                    "porques": {"type": "array", "items": {"type": "string"}},
                    "contencion": {"type": "string"}, "contencion_dias": {"type": ["integer", "null"]},
                    "acciones": {"type": "array", "items": _ACCION},
                    "indicador": {"type": "string"}, "meta": {"type": "string"}, "metodo": {"type": "string"},
                    "verificacion_dias": {"type": "integer"}},
                 "required": ["causa_categoria", "causa", "porques", "contencion", "acciones", "indicador", "meta",
                              "verificacion_dias"]},
                replantear_plan),
    H_REFERENCIA,
]
