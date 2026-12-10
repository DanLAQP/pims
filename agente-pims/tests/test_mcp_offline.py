"""Prueba del servidor MCP del Grupo B6 (mcp_gb6.py) sin API ni proceso aparte. Requiere requirements-mcp.txt;
si el paquete mcp no está instalado, se omite.
Ejecutar:  python tests/test_mcp_offline.py
"""
import asyncio
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

try:
    import mcp  # noqa: F401
except ImportError:
    mcp = None


def main():
    if mcp is None:
        print("OMITIDA: instale requirements-mcp.txt para probar el servidor MCP")
        return
    from test_remedia_offline import ConfigPrueba

    import mcp_gb6
    from app import create_app
    mcp_gb6._app = create_app(ConfigPrueba)  # BD temporal en lugar de la de desarrollo

    async def llamar(nombre, args):
        res = await mcp_gb6.mcp.call_tool(nombre, args)
        bloques = res[0] if isinstance(res, tuple) else res
        return json.loads(bloques[0].text)

    async def flujo():
        nombres = sorted(t.name for t in await mcp_gb6.mcp.list_tools())
        assert nombres == ["buscar_documentos", "buscar_nc_similares", "consultar_capas", "estado_ciclo",
                           "leer_documento", "revisar_escalamientos", "ver_hallazgos"], nombres
        rojo = await llamar("consultar_capas", {"rag": "ROJO"})
        assert rojo["coincidencias"] == 12, rojo["coincidencias"]
        assert len((await llamar("ver_hallazgos", {}))["hallazgos"]) == 8
        assert (await llamar("buscar_documentos", {"consulta": "escalamiento Rectorado"}))["resultados"]
        with mcp_gb6._app.app_context():
            from app.cli import crear_demo_unsa, importar_informe_unsa
            ev_id = importar_informe_unsa(crear_demo_unsa()).id
        assert any(c["ciclo"] == ev_id for c in (await llamar("estado_ciclo", {}))["ciclos"])
        estado = await llamar("estado_ciclo", {"ciclo": ev_id})
        assert estado["procedimiento"] == "GB6-PRC-NC-01" and len(estado["brechas"]) == 8
        esc = await llamar("revisar_escalamientos", {"ciclo": ev_id})
        assert esc["escalados_ahora"] == [] and "Rectorado" in esc["comunicacion_md"]
        assert (await llamar("revisar_escalamientos", {"ciclo": 9999}))["error"]
        return rojo["coincidencias"]

    n = asyncio.run(flujo())
    print(f"OK MCP · 7 herramientas · CAPAs ROJO {n}")


def test_mcp_offline():
    main()


if __name__ == "__main__":
    main()
