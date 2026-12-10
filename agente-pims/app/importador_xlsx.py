"""Entrada A1 desde los exportes .xlsx del sistema PIMS (reportes de auditorías e incidentes).

Así las no conformidades que registran GB3 (auditorías) y GB4 (incidentes) entran directo a Remedia sin copiar tablas.
Regla de privacidad: del reporte de incidentes solo se leen campos del incidente (título, descripción, tipo,
severidad, tratamiento y acciones); nunca los datos del representante, contactos ni correos.
"""
import io
import re
from collections import OrderedDict

from . import calculos
from .extensions import db
from .importador import _ajustar_largos
from .models import ResultadoControl

ENCABEZADOS = {"Código de auditoría": "auditorias", "Código del incidente": "incidentes"}
CLASIFICACION = {"M": ("NC", "Alto", "No conformidad mayor"), "N": ("NC", "Medio", "No conformidad menor"),
                 "O": ("P", "Bajo", "Observación")}
SEVERIDAD = {"H": "Alto", "M": "Medio", "L": "Bajo"}
TIPO_INCIDENTE = {"DL": "Fuga o exposición de datos", "UA": "Acceso no autorizado", "PH": "Phishing",
                  "MW": "Malware", "OT": "Otro"}
ESTADO_ACCION = {"O": "abierta", "C": "cerrada"}
PATRON_CLAUSULA = re.compile(r"(ISO(?:/IEC)?\s*27\d{3}:\d{4}\s+(?:A\.)?[\d.]+(?:\s*E\d+)?|D\.S\.\s*016-2024-JUS\s+art\.\s*\d+)")
PATRON_H = re.compile(r"\bH-(\d{1,2})\b")
PATRON_CORREO = re.compile(r"\s*<[^>]*@[^>]*>|\S+@\S+")


def _txt(v) -> str:
    return "" if v is None else str(v).strip()


def _corto(v, n=220) -> str:
    t = " ".join(_txt(v).split())
    return t if len(t) <= n else t[: n - 1] + "…"


def _lista(acciones, n=1500) -> str:
    texto = "; ".join(acciones)
    return texto if len(texto) <= n else texto[: n - 1] + "…"


def _sin_correo(v) -> str:
    return PATRON_CORREO.sub("", _txt(v)).strip(" ,;")


def leer_exporte(origen) -> dict:
    """origen: ruta, bytes o archivo. Devuelve tipo, metadatos y filas (dict por encabezado)."""
    import openpyxl
    if isinstance(origen, (bytes, bytearray)):
        origen = io.BytesIO(origen)
    wb = openpyxl.load_workbook(origen, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    filas = [list(f) for f in ws.iter_rows(values_only=True)]
    wb.close()
    meta, tipo, inicio = {}, "otro", None
    for i, f in enumerate(filas[:15]):
        primero = _txt(f[0]) if f else ""
        if primero in ENCABEZADOS:
            tipo, inicio = ENCABEZADOS[primero], i
            break
        if ":" in primero:
            k, v = primero.split(":", 1)
            meta[k.strip().lower()] = v.strip()
        elif primero and "titulo" not in meta:
            meta["titulo"] = primero
    if inicio is None:
        return {"tipo": "otro", "meta": meta, "filas": []}
    enc = [_txt(c) for c in filas[inicio]]
    datos = [dict(zip(enc, f)) for f in filas[inicio + 1:] if any(c is not None for c in f)]
    return {"tipo": tipo, "meta": meta, "filas": datos}


# ---------------------------------------------------------------- auditorías (GB3)
def auditorias(exp) -> list[dict]:
    """Lista las auditorías del reporte con su número de hallazgos."""
    res = OrderedDict()
    for f in exp["filas"]:
        cod = _txt(f.get("Código de auditoría"))
        if not cod:
            continue
        a = res.setdefault(cod, {"codigo": cod, "nombre": _txt(f.get("Nombre")), "estado": _txt(f.get("Estado")),
                                 "inicio": _txt(f.get("Fecha de inicio")), "hallazgos": set()})
        if _txt(f.get("Descripción (hallazgo)")):
            a["hallazgos"].add(_txt(f.get("Descripción (hallazgo)")))
    return [{**a, "hallazgos": len(a["hallazgos"])} for a in res.values()]


def hallazgos_auditoria(exp, codigo: str) -> list[dict]:
    """Agrupa las filas (una por acción) en hallazgos de la auditoría indicada."""
    grupos = OrderedDict()
    for f in exp["filas"]:
        if _txt(f.get("Código de auditoría")) != codigo or not _txt(f.get("Descripción (hallazgo)")):
            continue
        grupos.setdefault(_txt(f.get("Descripción (hallazgo)")), []).append(f)
    brechas, usados = [], set()
    for n, (desc, filas) in enumerate(grupos.items(), 1):
        f0 = filas[0]
        m = PATRON_H.search(desc)
        cod = f"H-{int(m.group(1)):02d}" if m else f"H-{n:02d}"
        if cod in usados:
            cod = f"H-{n:02d}"
        usados.add(cod)
        estado, riesgo, nombre_clas = CLASIFICACION.get(_txt(f0.get("Clasificación (hallazgo)")).upper(),
                                                        ("NC", "Medio", "Hallazgo"))
        clausulas = list(dict.fromkeys(c.strip() for c in PATRON_CLAUSULA.findall(desc)))
        acciones = [f"{_corto(f.get('Plan de acción'))} ({_sin_correo(f.get('Responsable (acción)')) or 'sin responsable'}"
                    f", compromiso {_txt(f.get('Fecha compromiso (acción)'))[:10] or '—'}, "
                    f"{ESTADO_ACCION.get(_txt(f.get('Estado (acción)')), _txt(f.get('Estado (acción)')) or '—')}"
                    f" {_txt(f.get('Avance (acción)'))}%)" for f in filas if _txt(f.get("Plan de acción"))]
        responsables = [_sin_correo(f.get("Responsable (acción)")) for f in filas if _txt(f.get("Responsable (acción)"))]
        brechas.append({
            "codigo": cod, "estado": estado, "riesgo": riesgo,
            "hallazgo": f"[{nombre_clas}] {desc}",
            "evidencia": _txt(f0.get("Evidencia (hallazgo)")) or "Según reporte de auditoría",
            "controles": ", ".join(clausulas),
            "recomendacion": ("Acciones ya registradas en el PIMS: " + _lista(acciones)) if acciones else "",
            "responsable": responsables[0] if responsables else "",
        })
    return brechas


# ---------------------------------------------------------------- incidentes (GB4)
def hallazgos_incidentes(exp, solo_abiertos: bool = False, solo_datos_personales: bool = True) -> list[dict]:
    grupos = OrderedDict()
    for f in exp["filas"]:
        cod = _txt(f.get("Código del incidente"))
        if cod:
            grupos.setdefault(cod, []).append(f)
    brechas = []
    for cod, filas in grupos.items():
        f0 = filas[0]
        if solo_abiertos and _txt(f0.get("Estado")).upper() == "C":
            continue
        if solo_datos_personales and not _txt(f0.get("¿Involucra datos personales?")).lower().startswith("s"):
            continue
        riesgo = SEVERIDAD.get(_txt(f0.get("Severidad")).upper(), "Medio")
        tipo = TIPO_INCIDENTE.get(_txt(f0.get("Tipo de incidente")).upper(), _txt(f0.get("Tipo de incidente")))
        estado_inc = "cerrado" if _txt(f0.get("Estado")).upper() == "C" else "pendiente"
        mejoras = {"¿Nuevas medidas de seguridad?": "nuevas medidas", "¿Mejoró procedimientos?": "procedimientos"}
        hechas = [v for k, v in mejoras.items() if _txt(f0.get(k)).upper() in ("Y", "SÍ", "SI")]
        acciones = [f"{_corto(f.get('Descripción (acción)'))} ({_sin_correo(f.get('Responsable (acción)')) or '—'}, "
                    f"{_txt(f.get('Fecha (acción)'))[:10] or '—'})" for f in filas if _txt(f.get("Descripción (acción)"))]
        brechas.append({
            "codigo": cod[:12], "estado": "NC", "riesgo": riesgo,
            "hallazgo": f"[Incidente {estado_inc} · {tipo}] {_txt(f0.get('Título'))}. {_txt(f0.get('Descripción'))}",
            "evidencia": (f"Reporte de incidentes GB4 · detectado {_txt(f0.get('Fecha de detección'))[:10] or '—'}"
                          + (f" · mejoras ya declaradas: {', '.join(hechas)}" if hechas else "")),
            "controles": "", "tratamiento": _txt(f0.get("Tratamiento afectado")),
            "recomendacion": ("Acciones del incidente: " + _lista(acciones)) if acciones else "",
            "responsable": _sin_correo(f0.get("Asignado a")) or next(
                (_sin_correo(f.get("Responsable (acción)")) for f in filas if _txt(f.get("Responsable (acción)"))), ""),
        })
    return brechas


def auditoria_por_defecto(lista: list[dict]) -> str:
    """La más reciente que no esté cerrada y tenga más de un hallazgo; si no hay, la primera."""
    abiertas = [a for a in lista if a["estado"] != "C" and a["hallazgos"] > 1]
    return (abiertas or lista or [{"codigo": ""}])[0]["codigo"]


def prefijo_capa(origen: str) -> str:
    """AUD-2026-013 → CAPA-26-013-R ; incidentes → CAPA-INC-R (R = generado por Remedia)."""
    m = re.match(r"AUD-\d{2}(\d{2})-(\d{3})", origen or "")
    return f"CAPA-{m.group(1)}-{m.group(2)}-R" if m else "CAPA-INC-R"


# ---------------------------------------------------------------- carga en el ciclo
def crear_brechas(evaluacion, brechas: list[dict]) -> int:
    for b in brechas:
        db.session.add(ResultadoControl(**_ajustar_largos(dict(
            evaluacion_id=evaluacion.id, control_id=None, codigo_origen=b["codigo"], controles_txt=b["controles"],
            tratamiento_txt=b.get("tratamiento", ""), estado=b["estado"], evidencia=b["evidencia"],
            hallazgo=b["hallazgo"], riesgo=b["riesgo"], recomendacion=b["recomendacion"],
            responsable=b["responsable"], horizonte=calculos.HORIZONTE[b["riesgo"]]))))
    db.session.commit()
    return len(brechas)
