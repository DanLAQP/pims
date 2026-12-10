"""Arma docs/docs_para_modelo: los documentos y registros con los que trabaja el agente del Grupo B6
(Acciones Correctivas) para el caso de la UNSA, sus versiones en texto (base de conocimiento del chat) y el zip
del entregable 1.

Uso (desde la raíz del repositorio):  python agente-pims/scripts/preparar_docs_para_modelo.py
Requiere: pymupdf, python-docx, openpyxl (solo para preparar; la aplicación no los necesita).
"""
import json
import re
import shutil
import sys
import zipfile
from datetime import date
from pathlib import Path

import fitz  # pymupdf
import openpyxl
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

sys.path.insert(0, str(Path(__file__).parent))
import datos_unsa as U  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"
DESTINO = DOCS / "docs_para_modelo"
GD = DOCS / "GestionDocumental"
EXPORTES = DOCS / "incidents_20261207_213654"
SKILL = RAIZ / "agente-pims" / "skills" / "acciones-correctivas"
ENTREGABLES = RAIZ / "entregables"

CARPETAS = {
    "1": "1_Procedimientos_y_registros_GB6",
    "2": "2_Entradas_de_no_conformidades",
    "3": "3_Procedimientos_relacionados",
    "4": "4_Registros_sinteticos_UNSA_llenados",
    "7": "7_Salidas_del_agente_Remedia",
    "5": "5_Exportes_del_sistema_PIMS",
    "6": "6_Skill_y_criterios_del_agente",
}

# documento original -> (carpeta, para qué lo usa el agente)
ORIGINALES = {
    "GB6-PRC-NC-01-v3.00.pdf": ("1", "Procedimiento de NC y acciones correctivas: los 8 pasos que sigue el agente."),
    "GB6-REG-CAPA-01-v8.00.pdf": ("1", "Bitácora CAPA con semáforo RAG: 18 CAPAs de AUD-2026-004."),
    "GB6-MEJ-01-v3.00.pdf": ("1", "Plan de mejora continua (cl. 10.1): iniciativas ROJO que generan NC."),
    "GB3-INF-AUD-01-v10.00.pdf": ("2", "Informe de auditoría AUD-2026-004: 8 hallazgos de origen de las CAPAs."),
    "GB3-ACT-REV-01-v7.00.pdf": ("2", "Acta de revisión por la dirección: decisiones y escalamientos."),
    "GB3-PRG-AUD-01-v7.00.pdf": ("2", "Programa anual de auditorías: cuándo se verifica la eficacia."),
    "GB4-REG-INC-01-v4.pdf": ("2", "Registro de incidentes: INC-013 enlazado a CAPA-26-004-01."),
    "GB8-KPI-TAB-01-v6.00.pdf": ("2", "Tablero KPI: indicadores de eficacia de las CAPAs."),
    "GB1-PTR-01-v7.00.pdf": ("2", "Plan de tratamiento de riesgos: riesgo RSK-2026-CAM-03 (H-01)."),
    "GB4-PRC-CAPA-01-v4.pdf": ("3", "Procedimiento de medidas correctivas (9 pasos) homologado con GB6."),
    "GB4-REG-CAPA-01-v4.pdf": ("3", "Formulario de medidas correctivas (apéndice)."),
    "GB4-PRC-INC-01-v5.pdf": ("3", "Respuesta a incidentes: contención que precede a la CAPA."),
    "GB8-PRC-IND-01-v3.00.pdf": ("3", "Medición y seguimiento: cómo se mide la eficacia."),
    "GB2-PRC-DOC-01-v3.00.pdf": ("3", "Control de documentos y registros: retención de la bitácora CAPA."),
    "GB2-ORG-01-v3.00.pdf": ("3", "Roles y responsabilidades del SGPI: a quién asignar acciones."),
    "GB2-POL-01-v3.00.pdf": ("3", "Política de privacidad de la UNSA."),
}
EXPORTES_SEL = {
    "audits_20261207_213637.xlsx": "Exporte de auditorías y hallazgos (checklist, plan de acción, avance).",
    "incidents_20261207_213654.xlsx": "Exporte de incidentes (fases de contención, análisis y resolución).",
    "risk_evaluations_20261207_213600.xlsx": "Exporte de evaluación y tratamiento de riesgos.",
}
PARA_POBLAR = RAIZ / "para_poblar"
PARA_POBLAR_SEL = {
    "audits_*.xlsx": "Exporte de auditorías 2019–2026 (AUD-2026-004 a 013): origen de los ciclos poblados.",
    "incidents_*.xlsx": "Exporte de incidentes GB4 2019–2026 (INC-001 a INC-035) con acciones por fase.",
    "process_*.xlsx": "Exporte de procesos GB5 (código, área, responsable y objetivo de cada proceso).",
}

AZUL = RGBColor(0x1F, 0x3A, 0x5F)
HOY = date(2026, 12, 8)


# ============================================================ utilidades docx
def doc_unsa(titulo, codigo, version, fecha, creado, revisado, aprobado):
    d = Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10.5)
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA")
    r.bold, r.font.size, r.font.color.rgb = True, Pt(13), AZUL
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(titulo)
    r.bold, r.font.size = True, Pt(15)
    t = d.add_table(rows=0, cols=2)
    t.style = "Light Grid Accent 1"
    for k, v in [("Código", codigo), ("Versión", version), ("Fecha de la versión", fecha), ("Creado por", creado),
                 ("Revisado por", revisado), ("Aprobado por", aprobado), ("Nivel de confidencialidad", "Confidencial"),
                 ("Naturaleza de los datos", "Información sintética con fines académicos (caso UNSA, Macro Grupo B)")]:
        c = t.add_row().cells
        c[0].text, c[1].text = k, v
    d.add_paragraph()
    return d


def tabla(d, encabezados, filas, estilo="Light Grid Accent 1"):
    t = d.add_table(rows=1, cols=len(encabezados))
    t.style = estilo
    for i, h in enumerate(encabezados):
        t.rows[0].cells[i].text = h
        for r in t.rows[0].cells[i].paragraphs[0].runs:
            r.bold = True
    for f in filas:
        c = t.add_row().cells
        for i, v in enumerate(f):
            c[i].text = str(v)
    d.add_paragraph()
    return t


def pie(d, texto="Documento sintético elaborado por el Grupo B6 para el caso académico UNSA. No contiene datos "
                  "personales reales de titulares."):
    p = d.add_paragraph()
    r = p.add_run(texto)
    r.italic, r.font.size = True, Pt(8.5)


# ============================================================ utilidades xlsx
CAB = PatternFill("solid", fgColor="1F3A5F")
RAG_COLOR = {"ROJO": "F4C7C3", "ÁMBAR": "FCE8B2", "VERDE": "B7E1CD"}


def hoja(ws, titulo, encabezados, filas, anchos=None):
    ws["A1"] = "UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA"
    ws["A1"].font = Font(bold=True, size=12, color="1F3A5F")
    ws["A2"] = titulo
    ws["A2"].font = Font(bold=True, size=11)
    ws["A3"] = "Información sintética — Grupo B6 (Acciones Correctivas) · Generado por: grupob6"
    ws["A3"].font = Font(italic=True, size=9, color="666666")
    for i, h in enumerate(encabezados, 1):
        c = ws.cell(row=5, column=i, value=h)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), CAB
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for r, fila in enumerate(filas, 6):
        for i, v in enumerate(fila, 1):
            c = ws.cell(row=r, column=i, value=v)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if v in RAG_COLOR:
                c.fill = PatternFill("solid", fgColor=RAG_COLOR[v])
    for i, a in enumerate(anchos or [18] * len(encabezados), 1):
        ws.column_dimensions[get_column_letter(i)].width = a
    ws.freeze_panes = "A6"
    return 6 + len(filas)  # primera fila libre


# ============================================================ registros sintéticos llenados
def capas_dict():
    out = []
    hz = {h[0]: h for h in U.HALLAZGOS}
    for cid, hid, causa, accion, pk, ppto, plazo, rag, estado, avance, vinculo in U.CAPAS:
        nombre, area, correo = U.persona(pk)
        h = hz[hid]
        vencida = date.fromisoformat(plazo) < HOY and estado != "CERRADA"
        out.append(dict(capa=cid, hallazgo=hid, clasificacion=U.CLASIFICACION[h[1]], clausula=h[2],
                        no_conformidad=h[3], causa_registrada=causa, causa_raiz_validada=U.PORQUES[hid][1],
                        categoria_causa=U.PORQUES[hid][0], accion=accion, responsable=nombre, area=area,
                        correo=correo, presupuesto_soles=ppto, plazo=plazo, rag="ROJO" if vencida else rag,
                        estado="VENCIDA" if vencida else estado, avance=avance, vinculo=vinculo,
                        escalada_rectorado=vencida))
    return out


def reg_bitacora(dest: Path, capas):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bitácora CAPA"
    enc = ["CAPA-ID", "Hallazgo", "Clasificación", "Cláusula 27701:2025", "No conformidad", "Causa registrada",
           "Categoría de causa", "Acción correctiva", "Responsable", "Área", "Correo", "Presupuesto (S/)",
           "Plazo", "RAG", "Estado", "Avance %", "Vínculo", "Escalada a Rectorado"]
    filas = [[c["capa"], c["hallazgo"], c["clasificacion"], c["clausula"], c["no_conformidad"], c["causa_registrada"],
              c["categoria_causa"], c["accion"], c["responsable"], c["area"], c["correo"], c["presupuesto_soles"],
              c["plazo"], c["rag"], c["estado"], c["avance"], c["vinculo"], "Sí" if c["escalada_rectorado"] else "No"]
             for c in capas]
    fin = hoja(ws, f"GB6-REG-NC-01 · Bitácora CAPA de {U.AUDITORIA} (corte {HOY.isoformat()})", enc, filas,
               [16, 8, 16, 9, 40, 28, 13, 42, 26, 24, 22, 11, 11, 8, 10, 8, 16, 10])
    ws.cell(row=fin + 1, column=11, value="Total").font = Font(bold=True)
    ws.cell(row=fin + 1, column=12, value=f"=SUM(L6:L{fin - 1})").font = Font(bold=True)

    ws = wb.create_sheet("5 Porqués")
    filas = []
    for hid, (cat, pq, causa) in U.PORQUES.items():
        filas.append([hid, cat] + pq + [causa, "Validada por OSI / DPO"])
    hoja(ws, "Análisis de causa raíz con los 5 porqués (paso 2 de GB6-PRC-NC-01)",
         ["Hallazgo", "Categoría", "Por qué 1", "Por qué 2", "Por qué 3", "Por qué 4", "Por qué 5", "Causa raíz",
          "Validación"], filas, [8, 13, 36, 36, 36, 36, 36, 40, 16])

    ws = wb.create_sheet("Indicadores")
    n = len(capas)
    venc = sum(c["estado"] == "VENCIDA" for c in capas)
    filas = [
        ["CAPAs abiertas de AUD-2026-004", n, "—", "Bitácora"],
        ["CAPAs vencidas (ROJO)", venc, "0", "Plazo < fecha de corte y sin cierre"],
        ["% de CAPAs vencidas", f"{venc / n:.0%}", "≤ 10 %", "Vencidas / total"],
        ["Avance promedio", f"{sum(c['avance'] for c in capas) / n:.0f} %", "≥ 80 % al 2027-02-28", "Promedio de avance"],
        ["CAPAs con eficacia verificada", 0, "100 % de las cerradas", "Cierres con medición del indicador"],
        ["Reincidencias detectadas", 1, "0", "CAPA-2022-002-04 → CAPA-26-004-04"],
        ["Presupuesto comprometido (S/)", sum(c["presupuesto_soles"] for c in capas), "—", "Suma de la bitácora"],
        ["Acumulado SGPI", "130 abiertas / 85 cerradas / 25 en curso / 20 vencidas", "—", "GB6-REG-CAPA-01 v8.0"],
    ]
    hoja(ws, "Indicadores de seguimiento (cl. 9.1 y 10.2) — alimentan GB8-KPI-TAB-01",
         ["Indicador", "Valor", "Meta", "Fórmula / fuente"], filas, [36, 40, 22, 40])

    ws = wb.create_sheet("Histórico")
    hoja(ws, "Enlaces históricos de cierre entre grupos", ["Período", "Grupo origen", "Incidente / hallazgo", "CAPA",
                                                            "Estado"],
         [["2026-S2", "GB3", "AUD-2026-004 recertificación multisede (8 hallazgos)", "CAPA-26-004-01…18", "ABIERTA"],
          ["2026", "GB4", "GB4-REG-INC-01 / INC-013: padrón Camaná", "CAPA-26-004-01", "ABIERTA"],
          ["2025", "GB6", "HIST-2025-01: USB con padrón Camaná (RSK-CAM-03)", "CAPA-26-004-01", "ABIERTA"],
          ["2025", "GB6", "HIST-2025-03: exposición del padrón Camaná", "CAPA-26-004-17", "ABIERTA"],
          ["2022", "GB6", "HIST-2022-03: reincidencia cuentas TES-GEN", "CAPA-26-004-04", "ABIERTA"]],
         [10, 12, 50, 20, 12])
    wb.save(dest)


def reg_formulario(dest: Path):
    c = next(x for x in capas_dict() if x["capa"] == "CAPA-26-004-04")
    cat, pq, causa = U.PORQUES["H-02"]
    d = doc_unsa("Formulario de Medida Correctiva — CAPA-26-004-04", "GB6-FOR-CAPA-04", "1.0", "2026-11-14",
                 U.LEAD_GB6, U.AUDITOR_LIDER, U.OSI)
    d.add_heading("1. Identificación de la no conformidad", level=2)
    tabla(d, ["Campo", "Registro"], [
        ("Origen", f"Auditoría interna {U.AUDITORIA}, hallazgo H-02 (No conformidad mayor)"),
        ("Requisito incumplido", "ISO/IEC 27701:2025 cl. 7.4 y control de acceso; Ley 29733 art. 9 y 16; "
                                 "D.S. 016-2024-JUS (medidas de seguridad)"),
        ("Descripción", c["no_conformidad"]),
        ("Evidencia objetiva", "Usuarios TES-GEN-01/02 activos en el directorio (captura 2026-10-22); 1 140 "
                               "operaciones de caja registradas con esas cuentas en octubre de 2026"),
        ("Proceso / área", "Caja y Tesorería — Sede central Arequipa"),
        ("Detectada por / fecha", "Ing. Miguel Ángel Paredes Núñez (auditor) — 2026-10-22"),
        ("¿Ya existía?", "Sí. Reincidencia de CAPA-2022-002-04 (cerrada en 2022 con una circular)"),
    ])
    d.add_heading("2. Corrección inmediata (contención)", level=2)
    tabla(d, ["Acción de contención", "Responsable", "Fecha", "Estado"], [
        ("Cambiar contraseñas de TES-GEN-01/02 y restringirlas al horario de caja", "OTI — Ing. L. Luque", "2026-10-23",
         "Ejecutada"),
        ("Activar registro de auditoría por estación para identificar al operador", "OTI — Ing. C. Zárate",
         "2026-10-27", "Ejecutada"),
    ])
    d.add_heading("3. Análisis de causa raíz (5 porqués)", level=2)
    for i, p in enumerate(pq, 1):
        d.add_paragraph(p, style="List Number")
    d.add_paragraph(f"Causa raíz ({cat}): {causa}").runs[0].bold = True
    d.add_heading("4. Acciones correctivas", level=2)
    tabla(d, ["#", "Acción", "Responsable", "Plazo", "Evidencia de cierre"], [
        ("1", "Habilitar sesiones nominales por ventanilla en el sistema de caja (parche del proveedor)",
         "CPC. Víctor Hugo Chávez Aguilar", "2027-01-15", "Acta de pase a producción y captura de configuración"),
        ("2", "Dar de baja definitiva TES-GEN-01/02 en el directorio", "Ing. Luis Guillermo Luque Condori",
         "2027-01-20", "Reporte del directorio sin cuentas genéricas"),
        ("3", "Incluir en GB6-PRC-NC-01 la verificación de eficacia obligatoria antes del cierre", U.LEAD_GB6,
         "2026-12-20", "GB6-PRC-NC-01 v4.0 aprobado"),
    ])
    d.add_heading("5. Verificación de eficacia", level=2)
    tabla(d, ["Indicador", "Meta", "Método", "Fecha de verificación"], [
        ("Cuentas genéricas activas en Tesorería", "0 durante 90 días", "Extracción mensual del directorio y logs "
         "de caja por operador nominal", "2027-04-20"),
    ])
    d.add_heading("6. Seguimiento RAG y escalamiento", level=2)
    tabla(d, ["Fecha", "Avance", "RAG", "Comentario"], [
        ("2026-10-10", "0 %", "ROJO", "Venció el plazo original sin ejecución"),
        ("2026-11-20", "20 %", "ROJO", "Escalada a Rectorado (acta GB6-ACT-ESC-01); nuevo plazo 2027-01-20"),
    ])
    d.add_heading("7. Comunicación y cambios al SGPI", level=2)
    d.add_paragraph("Se informará al Comité de Gobierno Digital y Privacidad, a Tesorería y a la OTI. Cambios: "
                    "GB6-PRC-NC-01 v4.0, actualización del riesgo en GB1-PTR-01 y del indicador en GB8-KPI-TAB-01.")
    d.add_heading("8. Cierre", level=2)
    tabla(d, ["Cierre de acciones", "Eficacia verificada por OSI / DPO", "Estado"],
          [("Pendiente", "Pendiente", "ABIERTA — ROJO (escalada)")])
    pie(d)
    d.save(dest)


def reg_acta_escalamiento(dest: Path, capas):
    rojas = [c for c in capas if c["rag"] == "ROJO"]
    d = doc_unsa("Acta de Escalamiento a Rectorado de CAPAs en ROJO", "GB6-ACT-ESC-01", "1.0", "2026-11-20",
                 U.LEAD_GB6, U.AUDITOR_LIDER, U.OSI)
    d.add_heading("1. Datos de la sesión", level=2)
    tabla(d, ["Campo", "Registro"], [
        ("Fecha y lugar", "2026-11-20, 10:00 h — Sala de sesiones del Rectorado (sesión mixta)"),
        ("Convoca", "Oficial de Seguridad de la Información (OSI / DPO)"),
        ("Participan", "Rectorado (preside), Comité de Gobierno Digital y Privacidad, OSI / DPO, Lead GB6, Auditor "
                       "Interno Líder, coordinadores de las filiales de Camaná y Majes, DUTIC"),
        ("Motivo", f"Paso 7 de GB6-PRC-NC-01: {len(rojas)} CAPAs de {U.AUDITORIA} en ROJO y 20 CAPAs vencidas del "
                   "acumulado; la recertificación de diciembre de 2026 queda condicionada (dictamen GB3-INF-AUD-01)"),
    ])
    d.add_heading("2. CAPAs escaladas", level=2)
    tabla(d, ["CAPA", "Hallazgo", "Acción", "Responsable", "Plazo original", "Avance"],
          [(c["capa"], c["hallazgo"], c["accion"], c["responsable"], c["plazo"], f"{c['avance']} %") for c in rojas])
    d.add_heading("3. Acuerdos", level=2)
    for a in [
        "Aprobar el plan de cierre semanal GB6-PLN-CIE-01 con hitos hasta el 2027-02-26 y reporte cada lunes al "
        "Rectorado.",
        "Asignar S/ 96 000 de la reserva institucional para renovar el convenio del SOC (CAPA-26-004-02) antes del "
        "2026-12-31.",
        "Aprobar la renovación de licencias MDM (CAPA-26-004-11) como gasto recurrente del presupuesto 2027.",
        "Prohibir nuevas excepciones de acceso VPN sin MFA; las vigentes caducan el 2026-12-15 (CAPA-26-004-13).",
        "Encargar al OSI / DPO la medición de eficacia de las CAPAs cerradas 2024–2025 (CAPA-26-004-18).",
        "Actualizar GB6-PRC-NC-01 a la versión 4.0 con frecuencia de seguimiento semanal para ROJO y umbral de "
        "escalamiento automático a los 15 días de vencida.",
    ]:
        d.add_paragraph(a, style="List Number")
    d.add_heading("4. Próxima revisión", level=2)
    d.add_paragraph("2026-12-21 (revisión quincenal del avance del plan de cierre).")
    pie(d)
    d.save(dest)


def reg_plan_cierre(dest: Path, capas):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Plan de cierre"
    semanas = ["2026-12-07", "2026-12-14", "2026-12-21", "2026-12-28", "2027-01-04", "2027-01-11", "2027-01-18",
               "2027-01-25", "2027-02-01", "2027-02-08", "2027-02-15", "2027-02-22"]
    vencidas = [c for c in capas if c["estado"] == "VENCIDA"]
    filas = []
    for i, c in enumerate(vencidas):
        hito = semanas[min(i, len(semanas) - 1)]
        filas.append([c["capa"], c["accion"], c["responsable"], c["plazo"], hito,
                      semanas[min(i + 4, len(semanas) - 1)], c["avance"], "ROJO", "Evidencia de cierre + medición"])
    for i, (cid, acc, pk, plazo) in enumerate(U.CAPAS_2025_VENCIDAS):
        filas.append([cid, acc, U.persona(pk)[0], plazo, semanas[min(i + 2, 11)], semanas[min(i + 5, 11)], 60,
                      "ROJO", "Evidencia de cierre + medición"])
    hoja(ws, "GB6-PLN-CIE-01 · Plan de cierre semanal de las 20 CAPAs vencidas (hasta 2027-02-26)",
         ["CAPA", "Acción", "Responsable", "Plazo original", "Hito semanal (inicio)", "Cierre comprometido",
          "Avance %", "RAG", "Criterio de cierre"], filas, [16, 46, 28, 12, 14, 14, 9, 8, 26])
    ws2 = wb.create_sheet("Reporte semanal")
    hoja(ws2, "Reporte semanal a Rectorado (cada lunes)",
         ["Semana", "CAPAs cerradas en la semana", "CAPAs vencidas restantes", "Escaladas", "Comentario"],
         [["2026-11-30", 0, 20, 12, "Línea base aprobada en acta GB6-ACT-ESC-01"],
          ["2026-12-07", 1, 19, 12, "CAPA-25-003-02: avisos actualizados (pendiente medición)"]],
         [12, 18, 18, 10, 50])
    wb.save(dest)


def reg_informe_eficacia(dest: Path):
    d = doc_unsa("Informe de Verificación de Eficacia de CAPAs 2024–2025 (muestreo de reincidencia)",
                 "GB6-INF-EFI-01", "1.0", "2026-11-30", "CPC. Rosa Elena Díaz Cáceres — Órgano de Control Institucional",
                 U.LEAD_GB6, U.OSI)
    d.add_heading("1. Objetivo y método", level=2)
    d.add_paragraph("Entregable parcial de la CAPA-26-004-18 (hallazgo H-08). Se verifica si las CAPAs cerradas en "
                    "2024–2025 eliminaron la causa raíz (ISO/IEC 27701:2025 cl. 10.2 d). Muestra dirigida de 10 de "
                    "las 85 CAPAs cerradas, priorizando riesgo alto y procesos con incidentes. Para cada una se mide "
                    "el indicador definido al cierre o, si no existía, uno equivalente.")
    d.add_heading("2. Resultados", level=2)
    tabla(d, ["CAPA", "Tema", "Acción ejecutada", "Indicador", "Meta", "Medición", "Dictamen", "Observación"],
          U.MUESTRA_EFICACIA)
    ef = sum(m[6] == "Eficaz" for m in U.MUESTRA_EFICACIA)
    d.add_heading("3. Conclusiones", level=2)
    for t in [f"{ef} de 10 CAPAs muestreadas son eficaces ({ef * 10} %); 2 no eficaces, 1 parcial y 1 pendiente.",
              "Las 2 no eficaces se cerraron con una medida administrativa (circular, GPO) sin cambio del proceso o de "
              "la tecnología que causaba la NC: el patrón coincide con la causa raíz de H-08.",
              "Recomendación: ningún cierre sin medición del indicador; reabrir CAPA-2022-002-04 como reincidencia "
              "(ya vinculada a CAPA-26-004-04) y CAPA-25-001-02 (dependiente de CI-2024-11)."]:
        d.add_paragraph(t, style="List Bullet")
    pie(d)
    d.save(dest)


def reg_informe_brechas_md(dest: Path):
    """Entrada A1 del agente Remedia: tabla de brechas importable en la interfaz."""
    lin = [f"# Informe de brechas para Remedia — {U.ORGANIZACION}", "",
           f"Origen: auditoría interna {U.AUDITORIA} (GB3-INF-AUD-01 v10.0), período 2026-09-14 al 2026-10-30. "
           "Información sintética del caso académico (Grupo B6).", "",
           "Estado: NC = no conformidad mayor o menor; P = observación (cumplimiento parcial).", "",
           "## 5. Brechas y recomendaciones", "",
           "| # | ID control | Brecha | Estado | Riesgo | Recomendación | Responsable sugerido | Plazo |",
           "|---|---|---|---|---|---|---|---|"]
    caps = capas_dict()
    for hid, cl, clau, texto, evid, ctrls, riesgo in U.HALLAZGOS:
        mis = [c for c in caps if c["hallazgo"] == hid]
        estado = "NC" if cl in "MN" else "P"
        rec = "; ".join(c["accion"] for c in mis)
        resp = mis[0]["area"]
        lin.append(f"| {hid} | {ctrls} | [{U.CLASIFICACION[cl]} · ISO/IEC 27701:2025 cl. {clau}] {texto} "
                   f"Evidencia: {evid}. | {estado} | {riesgo} | {rec} | {resp} | "
                   f"{'0–3 meses' if riesgo == 'Alto' else '3–6 meses'} |")
    dest.write_text("\n".join(lin) + "\n", encoding="utf-8")
    return "\n".join(lin)


# ============================================================ texto para el modelo
def limpiar(t: str) -> str:
    t = t.replace("­", "").replace("​", "").replace("⁠", "")
    t = re.sub(r"-\n(?=[a-záéíóúñ])", "", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r"(\. ){4,}\.?", " … ", t)  # puntos del índice
    return t.strip()


RUIDO_PDF = re.compile(r"^(Página \d+ de \d+|Confidencial|UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA|"
                       r".* ver\. \d+\.\d+ del \d{4}-\d{2}-\d{2}( Página \d+ de \d+)?)$")


def pdf_a_texto(pdf: Path) -> str:
    """Un bloque por línea (párrafo o celda de tabla), uniendo los saltos internos del bloque."""
    partes = []
    with fitz.open(pdf) as doc:
        for pagina in doc:
            for b in pagina.get_text("blocks", sort=True):
                t = re.sub(r"\s*\n\s*", " ", b[4].replace("­\n", "").replace("­", "")).strip()
                if t and (not RUIDO_PDF.match(t) or not partes):
                    partes.append(t)
    return limpiar("\n".join(partes))


def docx_a_texto(ruta: Path) -> str:
    """Párrafos y tablas en el orden del documento."""
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = Document(ruta)
    partes = []
    for el in d.element.body.iterchildren():
        if el.tag.endswith("}p"):
            t = Paragraph(el, d).text.strip()
            if t:
                partes.append(t)
        elif el.tag.endswith("}tbl"):
            for r in Table(el, d).rows:
                partes.append(" | ".join(c.text.strip() for c in r.cells))
    return limpiar("\n".join(partes))


# Columnas que nunca entran a la base del chat: datos del representante y contactos (regla de privacidad del proyecto)
COLUMNAS_PRIVADAS = {"Documento del representante", "Caducidad del documento", "Nombres", "Apellido paterno",
                     "Apellido materno", "Cargo", "Celular", "Correo del representante", "Teléfono de la entidad",
                     "Anexo", "Contacto DPO (correo)", "Contacto DPO (teléfono)"}
PATRON_CORREO = re.compile(r"\s*<[^>]*@[^>]*>|\S+@\S+")


def xlsx_a_texto(ruta: Path, max_filas=400) -> str:
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    partes = []
    for ws in wb.worksheets:
        partes.append(f"## Hoja: {ws.title}")
        vistos, omitir = set(), set()
        for i, r in enumerate(ws.iter_rows(values_only=True)):
            if i >= max_filas:
                partes.append("…(filas truncadas)")
                break
            if not omitir and any(str(c).strip() in COLUMNAS_PRIVADAS for c in r if c is not None):
                omitir = {j for j, c in enumerate(r) if c is not None and str(c).strip() in COLUMNAS_PRIVADAS}
            celdas = [PATRON_CORREO.sub("", str(c)).strip() for j, c in enumerate(r)
                      if j not in omitir and c is not None and str(c).strip()]
            celdas = [c for c in celdas if c]
            linea = " | ".join(celdas)
            if linea and linea not in vistos:
                vistos.add(linea)
                partes.append(linea)
    return limpiar("\n".join(partes))


def titulo_de(texto: str, nombre: str) -> str:
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    if lineas and lineas[0].startswith("UNIVERSIDAD") and len(lineas) > 1:
        return lineas[1]
    return lineas[0].lstrip("# ") if lineas else nombre


# ============================================================ principal
def main():
    DESTINO.mkdir(exist_ok=True)
    for viejo in DESTINO.iterdir():  # se vacía sin borrar la carpeta (puede estar abierta en el explorador)
        shutil.rmtree(viejo) if viejo.is_dir() else viejo.unlink()
    for c in CARPETAS.values():
        (DESTINO / c).mkdir(parents=True)
    (DESTINO / "texto").mkdir()
    (DESTINO / "datos").mkdir()
    indice = []

    for nombre, (k, uso) in ORIGINALES.items():
        shutil.copy2(GD / nombre, DESTINO / CARPETAS[k] / nombre)
        indice.append((CARPETAS[k], nombre, uso))
    for nombre, uso in EXPORTES_SEL.items():
        shutil.copy2(EXPORTES / nombre, DESTINO / CARPETAS["5"] / nombre)
        indice.append((CARPETAS["5"], nombre, uso))
    for patron, uso in PARA_POBLAR_SEL.items():  # exportes más recientes del PIMS (los que pueblan los ciclos)
        for ruta in sorted(PARA_POBLAR.glob(patron))[-1:]:
            shutil.copy2(ruta, DESTINO / CARPETAS["5"] / ruta.name)
            indice.append((CARPETAS["5"], ruta.name, uso))
    for rel in ["SKILL.md", "referencias/criterios-acciones.md", "plantillas/plan-acciones.md"]:
        dst = DESTINO / CARPETAS["6"] / Path(rel).name
        shutil.copy2(SKILL / rel, dst)
        indice.append((CARPETAS["6"], dst.name, "Skill acciones-correctivas: reglas y criterios del agente."))

    capas = capas_dict()
    c4 = DESTINO / CARPETAS["4"]
    sint = {
        "GB6-REG-NC-01_Bitacora_CAPA_UNSA_2026.xlsx": (reg_bitacora, "Bitácora CAPA llenada: 18 CAPAs, 5 porqués, "
                                                       "indicadores e histórico."),
        "GB6-FOR-CAPA-04_Formulario_medida_correctiva_TES-GEN.docx": (reg_formulario, "Formulario de medida correctiva "
                                                                      "llenado (8 pasos) de la reincidencia TES-GEN."),
        "GB6-ACT-ESC-01_Acta_escalamiento_Rectorado_2026-11-20.docx": (reg_acta_escalamiento, "Acta de escalamiento "
                                                                       "a Rectorado de las CAPAs en ROJO."),
        "GB6-PLN-CIE-01_Plan_cierre_semanal_CAPAs_vencidas.xlsx": (reg_plan_cierre, "Plan de cierre semanal de las "
                                                                   "20 CAPAs vencidas."),
        "GB6-INF-EFI-01_Informe_verificacion_eficacia_2024-2025.docx": (reg_informe_eficacia, "Informe de "
                                                                        "verificación de eficacia por muestreo."),
    }
    for nombre, (fn, uso) in sint.items():
        if fn in (reg_bitacora, reg_acta_escalamiento, reg_plan_cierre):
            fn(c4 / nombre, capas)
        else:
            fn(c4 / nombre)
        indice.append((CARPETAS["4"], nombre, uso))
    reg_informe_brechas_md(c4 / "Informe_brechas_AUD-2026-004_para_Remedia.md")
    indice.append((CARPETAS["4"], "Informe_brechas_AUD-2026-004_para_Remedia.md",
                   "Entrada A1 de Remedia: los 8 hallazgos listos para importar en la interfaz."))
    shutil.copy2(c4 / "Informe_brechas_AUD-2026-004_para_Remedia.md",
                 RAIZ / "agente-pims" / "app" / "datos" / "informe-unsa-aud-2026-004.md")

    # Salidas reales del agente (scripts/corrida_unsa.py con el LLM de producción)
    salidas = RAIZ / "agente-pims" / "scripts" / "salidas_remedia"
    usos = {"plan": "Plan de acciones correctivas generado por Remedia (cl. 10.2 a–c) para AUD-2026-004.",
            "escalamiento": "Comunicación de escalamiento a Rectorado generada por el sistema (paso 7).",
            "informe": "Informe de brechas del ciclo en Remedia.", "traza": "Traza de decisiones de los agentes."}
    if salidas.exists():
        for f in sorted(salidas.iterdir()):
            if f.suffix.lower() in (".md", ".html", ".json"):
                shutil.copy2(f, DESTINO / CARPETAS["7"] / f.name)
                if f.suffix.lower() == ".md":
                    uso = next((u for k, u in usos.items() if f.name.startswith(k)), "Salida del agente Remedia.")
                    indice.append((CARPETAS["7"], f.name, uso))

    # Datos estructurados que consulta la herramienta consultar_capas del chat
    (DESTINO / "datos" / "capas_unsa.json").write_text(json.dumps({
        "organizacion": U.ORGANIZACION, "auditoria": U.AUDITORIA, "fecha_corte": HOY.isoformat(),
        "hallazgos": [dict(id=h[0], clasificacion=U.CLASIFICACION[h[1]], clausula=h[2], descripcion=h[3],
                           evidencia=h[4], controles=h[5], riesgo=h[6], categoria_causa=U.PORQUES[h[0]][0],
                           porques=U.PORQUES[h[0]][1], causa_raiz=U.PORQUES[h[0]][2]) for h in U.HALLAZGOS],
        "capas": capas,
        "capas_2025_vencidas": [dict(capa=c[0], accion=c[1], responsable=U.persona(c[2])[0], plazo=c[3])
                                for c in U.CAPAS_2025_VENCIDAS],
        "muestra_eficacia": [dict(zip(["capa", "tema", "accion", "indicador", "meta", "medicion", "dictamen",
                                       "observacion"], m)) for m in U.MUESTRA_EFICACIA],
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    # Versiones en texto (lo que lee el agente)
    n = 0
    for carpeta, nombre, uso in indice:
        ruta = DESTINO / carpeta / nombre
        suf = ruta.suffix.lower()
        texto = (pdf_a_texto(ruta) if suf == ".pdf" else docx_a_texto(ruta) if suf == ".docx"
                 else xlsx_a_texto(ruta) if suf == ".xlsx" else ruta.read_text(encoding="utf-8"))
        cab = (f"---\narchivo: {carpeta}/{nombre}\ntitulo: {titulo_de(texto, nombre)}\nuso: {uso}\n---\n\n")
        (DESTINO / "texto" / (Path(nombre).stem + ".md")).write_text(cab + texto, encoding="utf-8")
        n += 1

    # Índice
    lin = ["# docs_para_modelo — Base documental del agente de Acciones Correctivas (Grupo B6)", "",
           f"Caso: **{U.ORGANIZACION}** · SGPI multisede (Arequipa, Camaná, El Pedregal–Majes) · "
           "ISO/IEC 27701:2025 cl. 10.2 y control A.3.16 · Ley N.° 29733 y D.S. 016-2024-JUS.", "",
           "Toda la información es **sintética** (caso académico del Macro Grupo B). No contiene datos reales de "
           "titulares.", "",
           "| Carpeta | Archivo | Para qué lo usa el agente |", "|---|---|---|"]
    lin += [f"| {c} | {a} | {u} |" for c, a, u in indice]
    lin += ["", "## Carpetas técnicas", "",
            "- `texto/`: versión en texto de cada documento. Es lo que indexa y lee el chat del agente "
            "(herramientas `buscar_documentos` y `leer_documento`).",
            "- `datos/capas_unsa.json`: bitácora estructurada; la usa la herramienta `consultar_capas` para contar y "
            "filtrar sin que el modelo calcule.", "",
            "Regenerar: `python agente-pims/scripts/preparar_docs_para_modelo.py`"]
    (DESTINO / "README.md").write_text("\n".join(lin) + "\n", encoding="utf-8")

    # Entregable 1 (zip): documentos y registros, sin las carpetas técnicas
    ENTREGABLES.mkdir(exist_ok=True)
    zipf = ENTREGABLES / "1_Documentos_y_registros_GB6_Acciones_Correctivas_UNSA.zip"
    with zipfile.ZipFile(zipf, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(DESTINO / "README.md", "GB6_Acciones_Correctivas_UNSA/README.md")
        for c in CARPETAS.values():
            for f in sorted((DESTINO / c).iterdir()):
                z.write(f, f"GB6_Acciones_Correctivas_UNSA/{c}/{f.name}")
    print(f"{len(indice)} documentos · {n} textos · zip: {zipf}")


if __name__ == "__main__":
    main()
