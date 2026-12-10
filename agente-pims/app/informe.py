"""Genera los entregables en Markdown a partir de la base de datos, respetando el orden de secciones de
skills/evaluacion-pims/plantillas/informe-brechas.md y skills/acciones-correctivas/plantillas/plan-acciones.md."""
from datetime import timedelta

from . import calculos
from .catalogo import DOMINIOS

AVISO_INFORME = "> Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante."
AVISO_PLAN = "> Este plan es una propuesta técnica orientativa y no constituye asesoría legal vinculante."
ORDEN_RIESGO = {"Alto": 0, "Medio": 1, "Bajo": 2}
ROL = {"responsable": "Responsable / titular del banco de datos", "encargado": "Encargado", "ambos": "Ambos"}


def _c(texto):
    return str(texto or "").replace("|", "/").replace("\n", " ").strip()


def _si(v):
    return "Sí" if v else "No"


def brechas_ordenadas(ev):
    return sorted((r for r in ev.resultados if r.estado in calculos.BRECHAS),
                  key=lambda r: (ORDEN_RIESGO.get(r.riesgo, 3), _num(r.codigo), r.control_id or "",
                                 r.tratamiento_id or 0))


def _num(codigo):
    digitos = "".join(ch for ch in codigo or "" if ch.isdigit())
    return int(digitos) if digitos else 0


def informe_brechas(ev) -> str:
    org = ev.organizacion
    rs = ev.resultados
    cont = {e: sum(1 for r in rs if r.estado == e) for e in ("C", "P", "NC", "SE", "NA")}
    brechas = brechas_ordenadas(ev)
    altos = [b for b in brechas if b.riesgo == "Alto"]
    trat_cod = {t.id: f"T{i}" for i, t in enumerate(org.tratamientos, 1)}
    fecha = (ev.finalizado or ev.creado).strftime("%Y-%m-%d")
    g = ev.indice_global

    L = [
        "# Informe de evaluación de cumplimiento en privacidad", "## ISO/IEC 27701 y Ley N.° 29733", "",
        "| Campo | Valor |", "|-------|-------|",
        f"| Organización | {_c(org.nombre)} |", f"| Sector / tamaño | {_c(org.sector)} / {_c(org.tamano)} |",
        f"| Rol evaluado | {ROL.get(org.rol, org.rol)} |", f"| Alcance | {_c(org.alcance)} |", f"| Fecha | {fecha} |",
        "| Versión de la norma | ISO/IEC 27701:2019 · Ley 29733 y Reglamento D.S. 016-2024-JUS |",
        f"| Nivel de confianza | {ev.confianza or 'Baja'} |",
        f"| Generado por | Agente PIMS (evaluación #{ev.id}) |", "", AVISO_INFORME, "", "---", "",
        "## 1. Resumen ejecutivo",
        f"- **Índice de cumplimiento global:** {g if g is not None else '—'} % ({calculos.semaforo(g)})",
        f"- **Controles evaluados:** {len(rs)} · C: {cont['C']} · P: {cont['P']} · NC: {cont['NC']} · "
        f"SE: {cont['SE']} · N/A: {cont['NA']}",
        f"- **Brechas de riesgo alto:** {len(altos)}", "- **Las 3 brechas más críticas:**",
    ]
    for i, b in enumerate(brechas[:3], 1):
        L.append(f"  {i}. {b.codigo} ({b.control_id} – {_c(b.tratamiento.nombre if b.tratamiento else 'Org')}): "
                 f"{_c(b.hallazgo)}")
    L += [f"- **Conclusión:** {_c(ev.resumen)}", "",
          "## 2. Contexto e inventario de tratamientos", _c(org.descripcion)[:1500], "",
          "| # | Tratamiento | Finalidad | Titulares | Categorías de datos | ¿Sensibles? | Base de legitimación | "
          "Encargados | Transferencia internacional | Conservación | ¿Inscrito en el RNPDP? |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in org.tratamientos:
        L.append(f"| {trat_cod[t.id]} | {_c(t.nombre)} | {_c(t.finalidad)} | {_c(t.titulares)} | "
                 f"{_c(t.categorias_datos)} | {_si(t.datos_sensibles)} | {_c(t.base_legal)} | {_c(t.encargados)} | "
                 f"{_si(t.transferencia_internacional)} | {_c(t.conservacion)} | {_c(t.inscrito_rnpdp)} |")

    L += ["", "## 3. Índice de cumplimiento por dominio",
          "| Dominio | C | P | NC | SE | N/A | Índice | Semáforo |", "|---|---|---|---|---|---|---|---|"]
    for dom, d in (ev.indice_dominios or {}).items():
        k = d["conteo"]
        L.append(f"| {dom} – {d['nombre']} | {k['C']} | {k['P']} | {k['NC']} | {k['SE']} | {k['NA']} | "
                 f"{d['indice'] if d['indice'] is not None else '—'} % | {calculos.semaforo(d['indice'])} |")
    L.append(f"| **Total** | {cont['C']} | {cont['P']} | {cont['NC']} | {cont['SE']} | {cont['NA']} | "
             f"**{g if g is not None else '—'} %** | {calculos.semaforo(g)} |")

    L += ["", "## 4. Matriz de evaluación detallada",
          "| ID | Control | Tratamiento | Evidencia observada | Hallazgo | Estado | Riesgo | Ref. ISO/IEC 27701 | "
          "Ref. Ley 29733 / Regl. |", "|---|---|---|---|---|---|---|---|---|"]
    orden = "GLDMRSE"
    for r in sorted(rs, key=lambda r: (orden.index(r.control.dominio), int(r.control_id[1:]), r.tratamiento_id or 0)):
        L.append(f"| {r.control_id} | {_c(r.control.nombre)} | {trat_cod.get(r.tratamiento_id, 'Org')} | "
                 f"{_c(r.evidencia)} | {_c(r.hallazgo or r.justificacion)} | {r.estado} | {r.riesgo or '—'} | "
                 f"{_c(r.control.iso)} | {_c(r.control.ley)} |")

    L += ["", "## 5. Brechas y recomendaciones",
          "| # | ID control | Brecha | Riesgo | Recomendación (acción/entregable) | Responsable sugerido | Plazo |",
          "|---|---|---|---|---|---|---|"]
    for b in brechas:
        riesgo = b.riesgo + (f" ({_c(b.agravante)})" if b.agravante else "")
        L.append(f"| {b.codigo} | {b.control_id} / {trat_cod.get(b.tratamiento_id, 'Org')} | {_c(b.hallazgo)} | "
                 f"{riesgo} | {_c(b.recomendacion)} | {_c(b.responsable)} | {b.horizonte} |")

    L += ["", "## 6. Hoja de ruta", "| Horizonte | Acciones |", "|---|---|"]
    for nivel, etiqueta in (("Alto", "0–3 meses (prioridad 1)"), ("Medio", "3–6 meses (prioridad 2)"),
                            ("Bajo", "6–12 meses (prioridad 3)")):
        acc = "; ".join(f"{b.codigo}: {_c(b.recomendacion)}" for b in brechas if b.riesgo == nivel) or "—"
        L.append(f"| {etiqueta} | {acc} |")

    se = [b for b in brechas if b.estado == "SE"]
    L += ["", "## 7. Limitaciones y supuestos", f"- {_c(ev.limitaciones) or 'Sin limitaciones declaradas.'}",
          f"- Controles marcados como SE: {len(se)}" + (
              f" ({', '.join(sorted({b.control_id for b in se}))}); se requiere evidencia documental para cerrarlos."
              if se else "."),
          "- La clasificación fue realizada por un agente de IA bajo reglas deterministas; debe ser revisada por "
          "un profesional antes de su uso formal.",
          "- Las referencias normativas deben verificarse contra los textos oficiales vigentes.", "",
          "## 8. Próximos pasos sugeridos",
          "- Revisar y aprobar el plan de acciones correctivas generado (ver documento adjunto).",
          "- Recopilar evidencias de los controles SE y ejecutar una nueva evaluación para medir el avance."]
    return "\n".join(L) + "\n"


def plan_acciones(ev) -> str:
    planes = sorted(ev.planes, key=lambda p: p.codigo)
    corr = [p for p in planes if p.tipo == "correctiva"]
    verif = [p for p in planes if p.tipo == "verificacion"]
    cont = {e: sum(1 for r in ev.resultados if r.estado == e) for e in ("NC", "P", "SE")}
    inicio = ev.fecha_inicio or (ev.finalizado or ev.creado).date()
    t = calculos.tablero(ev)
    hor = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for p in corr:
        hor[p.riesgo] = hor.get(p.riesgo, 0) + 1
    con_contencion = [p for p in corr if p.contencion_dias]

    def fecha(dias):
        return (inicio + timedelta(days=dias)).isoformat() if dias is not None else "—"

    origen = _c(ev.informe_origen) or f"Ciclo #{ev.id}"
    if ev.indice_global is not None:
        origen += f" · índice {ev.indice_global} %"
    L = ["# Plan de acciones correctivas PIMS", "## ISO/IEC 27701 (cl. 10 / 27001 cl. 10.2) y Ley N.° 29733", "",
         "| Campo | Valor |", "|---|---|",
         f"| Organización | {_c(ev.organizacion.nombre)} |",
         f"| Informe de origen | {origen} |",
         f"| Fecha de inicio del plan | {inicio.isoformat()} |",
         f"| Brechas recibidas | NC: {cont['NC']} · P: {cont['P']} · SE: {cont['SE']} |",
         f"| Planes generados | {len(planes)} (contención inmediata en {len(con_contencion)}) |",
         *([f"| Procedimiento interno | {calculos.PROC_UNSA} (8 pasos; semáforo RAG y escalamiento a Rectorado) |",
            f"| Presupuesto total | S/ {t['presupuesto']:,} |",
            f"| Semáforo RAG | ROJO {t['rag']['ROJO']} · ÁMBAR {t['rag']['ÁMBAR']} · VERDE {t['rag']['VERDE']} |"]
           if calculos.es_unsa(ev) else []),
         "| Generado por | Remedia (agente de acciones correctivas) |", "", AVISO_PLAN, "",
         "## 1. Resumen",
         f"- Planes por horizonte: 0–3 meses {hor['Alto']} · 3–6 meses {hor['Medio']} · 6–12 meses {hor['Bajo']}",
         "- Causas raíz más frecuentes: " + (", ".join(f"{k} ({v})" for k, v in t["categorias"].items()) or "—"),
         f"- {_c(ev.resumen_plan) or '—'}", "",
         "## 2. Contención inmediata (≤ 7 días)",
         "| Plan | Brecha | Acción de contención | Responsable | Fecha límite | Ejecutada |", "|---|---|---|---|---|---|"]
    for p in con_contencion:
        resp = p.acciones[0].responsable if p.acciones else "—"
        L.append(f"| {p.codigo} | {', '.join(b.codigo for b in p.brechas)} | {_c(p.contencion)} | {_c(resp)} | "
                 f"{fecha(p.contencion_dias)} | {p.contencion_ejecutada or '—'} |")

    L += ["", "## 3. Planes de acción"]
    for p in corr:
        controles = sorted({c.strip() for b in p.brechas for c in b.controles.split(",") if c.strip()})
        refs_iso = sorted({b.ref_iso for b in p.brechas if b.ref_iso})
        refs_ley = sorted({b.ref_ley for b in p.brechas if b.ref_ley})
        L += [f"### {p.codigo} – {_c(p.titulo)}" + (f" (versión {p.version})" if p.version > 1 else ""),
              "| Campo | Detalle |", "|---|---|",
              f"| Brechas / controles | {', '.join(b.codigo for b in p.brechas)} · {', '.join(controles)} |",
              f"| Riesgo | {p.riesgo} |", f"| Estado | {p.estado} |",
              *([f"| Semáforo RAG | {calculos.rag_plan(p)[0]} – {_c(calculos.rag_plan(p)[1])} |",
                 f"| NC similares (paso 3) | {_c(p.nc_similares) or '—'} |",
                 f"| Reincidencia de | {_c(p.reincidencia_de) or 'No'} |"] if calculos.es_unsa(ev) else []),
              f"| Causa raíz | {p.causa_categoria}: {_c(p.causa)} |",
              "| Porqués | " + " ".join(f"{i}. {_c(q)}" for i, q in enumerate(p.porques or [], 1)) + " |",
              f"| Contención | {_c(p.contencion)} |",
              "| Acciones | " + "<br>".join(f"{_c(a.descripcion)} – {_c(a.responsable)} – {fecha(a.plazo_dias)}"
                                           + (f" – S/ {a.presupuesto:,}" if a.presupuesto is not None else "")
                                           + f" ({a.estado})" for a in p.acciones) + " |",
              "| Evidencia de cierre | " + "<br>".join(_c(a.evidencia_presentada or a.evidencia_cierre)
                                                     for a in p.acciones) + " |",
              f"| Verificación de eficacia | Indicador: {_c(p.indicador)} · Meta: {_c(p.meta)} · "
              f"Método: {_c(p.metodo)} · Fecha: {p.verificacion_dias} días después del cierre"
              + (f" · Medición: {_c(p.medicion)}" if p.medicion else "") + " |",
              "| Estado esperado del control | C |",
              f"| Referencias | ISO/IEC 27701 {'; '.join(refs_iso) or '—'} · Ley 29733 {'; '.join(refs_ley) or '—'} |",
              f"| Depende de | {_c(p.dependencias) or '—'} |"]
        if calculos.es_unsa(ev):
            L.append(f"| Presupuesto (paso 4) | S/ {calculos.presupuesto_plan(p):,} |")
            L.append(f"| Cambios al SGPI (paso 8) | {_c(p.cambios_sgpi) or '—'} |")
            if p.escalado:
                L.append(f"| Escalado a Rectorado (paso 7) | {p.escalado.isoformat()} · {_c(p.escalamiento)} |")
        if p.dictamen:
            L.append(f"| Último dictamen | {_c(p.dictamen)} |")
        for h in p.historial or []:
            L.append(f"| Versión {h.get('version')} (No eficaz) | Causa: {_c(h.get('causa'))} · "
                     f"Medición: {_c(h.get('medicion'))} |")
        L.append("")

    L += ["## 4. Acciones de verificación (controles SE)",
          "| Brechas | Evidencia a recopilar | Responsable | Fecha | Estado |", "|---|---|---|---|---|"]
    for p in verif:
        brechas = ", ".join(f"{b.codigo} ({b.controles})" for b in p.brechas)
        for a in p.acciones:
            L.append(f"| {brechas} | {_c(a.descripcion)} | {_c(a.responsable)} | {fecha(a.plazo_dias)} | {a.estado} |")

    pct = lambda v: f"{v} %" if v is not None else "—"  # noqa: E731
    L += ["", "## 5. Tablero de seguimiento", "| Indicador | Valor actual | Meta |", "|---|---|---|",
          f"| Avance del plan | {pct(t['avance'])} | 100 % al vencer el último plazo |",
          f"| Eficacia | {pct(t['eficacia'])} | ≥ 90 % |",
          f"| Vencidas | {len(t['vencidas'])}{' (' + ', '.join(t['vencidas']) + ')' if t['vencidas'] else ''} | 0 |",
          f"| Contención a tiempo | {pct(t['contencion_a_tiempo'])} | 100 % |",
          f"| Reincidencia | {len(t['reincidencia'])}{' (' + ', '.join(t['reincidencia']) + ')' if t['reincidencia'] else ''} | 0 |",
          *([f"| Semáforo ROJO | {t['rag']['ROJO']} | 0 |",
             f"| Escaladas a Rectorado | {len(t['escaladas'])}{' (' + ', '.join(t['escaladas']) + ')' if t['escaladas'] else ''}"
             f" · pendientes de escalar: {len(t['por_escalar'])} | Todo ROJO escalado |",
             f"| Presupuesto comprometido | S/ {t['presupuesto']:,} | — |"] if calculos.es_unsa(ev) else []),
          "", "## 6. Limitaciones y supuestos",
          "- Las causas raíz fueron planteadas por un agente de IA a partir del informe; confirmarlas es la primera "
          "acción de cada plan.",
          "- Los dictámenes de cierre y eficacia del agente verificador dependen de la evidencia registrada por los "
          "responsables y deben ser revisados por el oficial de datos personales.",
          "- Los plazos legales deben verificarse en el Reglamento D.S. 016-2024-JUS vigente."]
    return "\n".join(L) + "\n"


def comunicacion_escalamiento(ev) -> str:
    """Paso 7 de GB6-PRC-NC-01: comunicación al Rectorado de los planes en ROJO (sale del sistema, no del modelo)."""
    from datetime import date
    hoy = date.today()
    rojos = [p for p in sorted(ev.planes, key=lambda p: p.codigo) if calculos.rag_plan(p, hoy)[0] == "ROJO"]
    t = calculos.tablero(ev)
    L = ["# Comunicación de escalamiento al Rectorado", f"## {calculos.PROC_UNSA} · paso 7", "",
         "| Campo | Valor |", "|---|---|",
         f"| Organización | {_c(ev.organizacion.nombre)} |",
         f"| Origen | {_c(ev.informe_origen) or f'Ciclo #{ev.id}'} |",
         f"| Fecha | {hoy.isoformat()} |",
         "| De | Oficina de Seguridad de la Información (OSI) / Oficial de Datos Personales |",
         "| Para | Rectorado (con copia al Comité de Seguridad y Privacidad) |",
         f"| Semáforo del ciclo | ROJO {t['rag']['ROJO']} · ÁMBAR {t['rag']['ÁMBAR']} · VERDE {t['rag']['VERDE']} |", "",
         "## 1. Planes en ROJO",
         "| Plan | NC | Responsable | Motivo | Presupuesto | Escalado |", "|---|---|---|---|---|---|"]
    for p in rojos:
        resp = ", ".join(sorted({a.responsable for a in p.acciones})) or "—"
        L.append(f"| {p.codigo} | {', '.join(b.codigo for b in p.brechas)} | {_c(resp)} | "
                 f"{_c(calculos.rag_plan(p, hoy)[1])} | S/ {calculos.presupuesto_plan(p):,} | "
                 f"{p.escalado.isoformat() if p.escalado else 'pendiente'} |")
    if not rojos:
        L.append("| — | — | — | No hay planes en ROJO | — | — |")
    L += ["", "## 2. Decisiones solicitadas",
          "- Confirmar responsables y asignar recursos a los planes en ROJO.",
          "- Fijar nueva fecha de compromiso (máximo 30 días) y exigir evidencia en la bitácora GB6-REG-NC-01.",
          "- Para planes «No eficaz», aprobar el replanteamiento con nueva causa raíz.", "",
          "## 3. Seguimiento",
          "- La OSI reportará el avance en el tablero GB8-KPI-TAB-01 y en la siguiente revisión por la dirección.",
          "- El semáforo lo calcula el sistema con reglas fijas: ROJO = vencida, contención fuera de plazo, "
          "verificación de eficacia vencida o no eficaz."]
    return "\n".join(L) + "\n"


def cronograma(ev) -> list[dict]:
    """Datos para el cronograma: barra hasta el último plazo, marca de contención y de verificación."""
    planes = sorted(ev.planes, key=lambda p: p.codigo)
    if not planes:
        return []
    filas = []
    for p in planes:
        fin = max((a.plazo_dias for a in p.acciones), default=0)
        filas.append({"plan": p, "fin": fin, "contencion": p.contencion_dias,
                      "verificacion": fin + (p.verificacion_dias or 0)})
    escala = max(f["verificacion"] for f in filas) or 1
    for f in filas:
        f["pct_fin"] = round(f["fin"] / escala * 100, 1)
        f["pct_contencion"] = round(f["contencion"] / escala * 100, 1) if f["contencion"] else None
        f["pct_verif"] = round(f["verificacion"] / escala * 100, 1)
    return filas
