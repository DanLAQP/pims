"""Servidor MCP del Grupo B6 (Acciones Correctivas): expone a otros agentes del Macro Grupo B las herramientas de
consulta de Remedia, de solo lectura. Escalar a Rectorado es la única acción que escribe y sigue la regla en código.

Uso (desde agente-pims/, con el entorno virtual):
  pip install -r requirements-mcp.txt
  python mcp_gb6.py                      transporte stdio (Claude Code, Claude Desktop, otro agente)
  claude mcp add remedia-gb6 -- <ruta>/.venv/Scripts/python.exe <ruta>/agente-pims/mcp_gb6.py

Mismas reglas que el chat: las cifras salen de la bitácora (consultar_capas) y del tablero, nunca del modelo.
"""
import sys
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
load_dotenv(RAIZ / ".env")

from mcp.server.fastmcp import FastMCP  # noqa: E402

mcp = FastMCP("remedia-gb6", instructions=(
    "Herramientas del Grupo B6 (Acciones Correctivas, UNSA): bitácora CAPA, hallazgos de AUD-2026-004, base "
    "documental GB6 y estado de los planes de Remedia (semáforo RAG, presupuesto, escalamiento). Datos sintéticos."))
_app = None


def _contexto():
    global _app
    if _app is None:
        from app import create_app
        _app = create_app(marcar_huerfanas=False)
    return _app.app_context()


def _ctx(ciclo: int = 0):
    from app.agentes.motor import Contexto
    return Contexto(None, "mcp", {"registro": [], "fuentes": [], "evaluacion_id": ciclo or None})


@mcp.tool()
def consultar_capas(rag: str = "", estado: str = "", responsable: str = "", hallazgo: str = "", texto: str = "",
                    solo_vencidas: bool = False) -> dict:
    """Filtra y cuenta las CAPAs de la bitácora GB6-REG-CAPA-01 (rag ROJO/ÁMBAR/VERDE, estado, responsable,
    hallazgo H-xx, texto libre; solo_vencidas usa la fecha de hoy). Devuelve conteos, presupuesto y la lista."""
    from app.agentes import chat
    with _contexto():
        return chat.consultar_capas(_ctx(), rag, estado, responsable, hallazgo, texto, solo_vencidas)


@mcp.tool()
def ver_hallazgos() -> dict:
    """Los 8 hallazgos de la auditoría AUD-2026-004 con clasificación, cláusula, 5 porqués y causa raíz."""
    from app.agentes import chat
    with _contexto():
        return chat.ver_hallazgos(_ctx())


@mcp.tool()
def buscar_documentos(consulta: str, documento: str = "", max_resultados: int = 5) -> dict:
    """Búsqueda en la base documental GB6 (procedimientos, registros, auditorías, incidentes). Cita el código."""
    from app.agentes import chat
    with _contexto():
        return chat.buscar_documentos(_ctx(), consulta, documento, max_resultados)


@mcp.tool()
def leer_documento(documento: str, desde: int = 0) -> dict:
    """Lee un documento de la base por su código (p. ej. GB6-PRC-NC-01) desde el carácter indicado."""
    from app.agentes import chat
    with _contexto():
        return chat.leer_documento(_ctx(), documento, desde)


@mcp.tool()
def buscar_nc_similares(consulta: str) -> dict:
    """Paso 3 de GB6-PRC-NC-01: NC y CAPAs anteriores parecidas (para detectar reincidencias)."""
    from app.agentes import herramientas
    with _contexto():
        return herramientas.buscar_nc_similares(_ctx(), consulta)


@mcp.tool()
def estado_ciclo(ciclo: int = 0, codigo_plan: str = "") -> dict:
    """Tablero y planes de un ciclo de Remedia (sin ciclo: lista los disponibles). Con codigo_plan, el detalle:
    causa raíz, acciones, presupuesto, semáforo RAG y escalamiento."""
    from app.agentes import chat
    with _contexto():
        r = chat.estado_remedia(_ctx(ciclo), codigo_plan)
        if not ciclo and r.get("ciclos_disponibles") is not None:
            return {"ciclos": r["ciclos_disponibles"], "nota": "Indique ciclo=<id> para ver su tablero y planes."}
        return r


@mcp.tool()
def revisar_escalamientos(ciclo: int) -> dict:
    """Paso 7 de GB6-PRC-NC-01: recalcula el semáforo y escala a Rectorado los planes en ROJO aún no escalados.
    La regla está en el código; devuelve los planes escalados y la comunicación en Markdown."""
    from app import calculos, informe
    from app.agentes import orquestador
    from app.extensions import db
    from app.models import Evaluacion
    with _contexto():
        ev = db.session.get(Evaluacion, ciclo)
        if not ev:
            return {"error": True, "mensaje": f"No existe el ciclo {ciclo}."}
        if not calculos.es_unsa(ev):
            return {"error": True, "mensaje": "El ciclo no aplica GB6-PRC-NC-01."}
        nuevos = orquestador.revisar_escalamientos(ev)
        return {"escalados_ahora": nuevos, "rag": calculos.tablero(ev)["rag"],
                "comunicacion_md": informe.comunicacion_escalamiento(ev)}


if __name__ == "__main__":
    mcp.run()
