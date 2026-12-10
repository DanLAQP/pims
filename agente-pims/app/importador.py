"""Importa las brechas (entrada A1 del skill acciones-correctivas) desde un informe de evaluación PIMS.

Acepta el informe completo en Markdown o solo la tabla de la sección 5 ("Brechas y recomendaciones"):
| # | ID control | Brecha | [Estado] | Riesgo | Recomendación | Responsable sugerido | Plazo |
Las columnas se identifican por su encabezado, así que el orden puede variar.
"""
import re

from . import calculos
from .extensions import db
from .models import Control, ResultadoControl

PATRON_CONTROL = re.compile(r"\b([GLDMRSE][1-8])\b")
PATRON_TRAT = re.compile(r"\(([^)]*T\d[^)]*)\)")
SIN_EVIDENCIA = ("sin evidencia", "no se sabe", "no se conoce", "confirmar si existe", "a verificar", "posible ")


def _celdas(linea: str) -> list[str]:
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def _columna(encabezados, *claves):
    for i, h in enumerate(encabezados):
        hn = calculos._norm(h)
        if any(k in hn for k in claves):
            return i
    return None


def _tablas(texto: str):
    """Genera (encabezados, filas) de cada tabla Markdown del texto."""
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        if lineas[i].strip().startswith("|") and i + 1 < len(lineas) and re.match(r"^\s*\|?\s*:?-{2,}", lineas[i + 1]):
            enc = _celdas(lineas[i])
            j = i + 2
            filas = []
            while j < len(lineas) and lineas[j].strip().startswith("|"):
                filas.append(_celdas(lineas[j]))
                j += 1
            yield enc, filas
            i = j
        else:
            i += 1


def extraer_tabla_brechas(texto: str) -> list[dict]:
    """Filas de la tabla de brechas. Prefiere una tabla con columna «Brecha» (sección 5 del informe)
    sobre una con «Hallazgo» (la matriz detallada de la sección 4)."""
    candidatas = []
    for enc, filas in _tablas(texto):
        c_riesgo = _columna(enc, "riesgo")
        c_brecha = _columna(enc, "brecha")
        prioridad = 0
        if c_brecha is None:
            c_brecha, prioridad = _columna(enc, "hallazgo"), 1
        if c_brecha is None or c_riesgo is None or not filas:
            continue
        cols = {"codigo": 0, "control": _columna(enc, "control"), "brecha": c_brecha,
                "estado": _columna(enc, "estado"), "riesgo": c_riesgo, "recomendacion": _columna(enc, "recomendaci"),
                "responsable": _columna(enc, "responsable"), "plazo": _columna(enc, "plazo", "horizonte")}
        datos = []
        for celdas in filas:
            fila = {k: (celdas[v] if v is not None and v < len(celdas) else "") for k, v in cols.items()}
            if fila["brecha"]:
                datos.append(fila)
        if datos:
            candidatas.append((prioridad, datos))
    candidatas.sort(key=lambda x: x[0])
    return candidatas[0][1] if candidatas else []


def _riesgo(txt: str) -> str:
    t = calculos._norm(txt)
    return "Alto" if "alto" in t else "Bajo" if "bajo" in t else "Medio"


def _estado(fila: dict) -> str:
    t = calculos._norm(fila.get("estado", ""))
    if t:
        if "se" == t or "sin evidencia" in t:
            return "SE"
        if t in ("p", "parcial"):
            return "P"
        return "NC"
    texto = calculos._norm(fila["brecha"])
    return "SE" if any(k in texto for k in SIN_EVIDENCIA) else "NC"


def _ajustar_largos(datos: dict) -> dict:
    """Recorta los textos al largo de su columna (PostgreSQL rechaza valores más largos)."""
    cols = ResultadoControl.__table__.columns
    for k, v in datos.items():
        largo = getattr(cols[k].type, "length", None)
        if isinstance(v, str) and largo and len(v) > largo:
            datos[k] = v[: largo - 1] + "…"
    return datos


def importar_brechas(evaluacion, texto: str) -> int:
    """Crea una brecha por fila. Devuelve cuántas se importaron."""
    filas = extraer_tabla_brechas(texto)
    validos = {c.id for c in Control.query.all()}
    for n, f in enumerate(filas, 1):
        ids = [c for c in PATRON_CONTROL.findall(f.get("control", "")) if c in validos]
        codigo = (f.get("codigo") or "").strip()
        if not re.match(r"^[A-Za-z]{0,3}-?\d+$", codigo):  # B1, H-01
            codigo = f"B{n}"
        trat = PATRON_TRAT.search(f["brecha"]) or PATRON_TRAT.search(f.get("control", ""))
        riesgo = _riesgo(f.get("riesgo", ""))
        datos = dict(
            evaluacion_id=evaluacion.id, control_id=ids[0] if ids else None, codigo_origen=codigo,
            controles_txt=", ".join(dict.fromkeys(ids)) or (f.get("control") or ""),
            tratamiento_txt=trat.group(1) if trat else "", estado=_estado(f), evidencia="Según informe de origen",
            hallazgo=f["brecha"], riesgo=riesgo, recomendacion=f.get("recomendacion", ""),
            responsable=f.get("responsable", ""), horizonte=f.get("plazo") or calculos.HORIZONTE[riesgo])
        db.session.add(ResultadoControl(**_ajustar_largos(datos)))
    db.session.commit()
    return len(filas)
