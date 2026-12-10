"""Prueba del caso UNSA (Grupo B6) y del chat Consultor CAPA SIN llamar a la API.
Usa la base documental real de docs/docs_para_modelo y un modelo simulado con guion.
Ejecutar:  python tests/test_chat_offline.py
"""
import json
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

from app import conocimiento, create_app, routes  # noqa: E402
from app.agentes import motor_compat  # noqa: E402
from app.config import Config  # noqa: E402
from app.models import Conversacion, Evaluacion, MensajeChat  # noqa: E402

KB = Path(__file__).resolve().parents[2] / "docs" / "docs_para_modelo"


class ConfigPrueba(Config):
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{tempfile.mkdtemp()}/chat.db"
    LLM_PROVIDER = "gemini"
    GEMINI_API_KEY = "clave-falsa"
    LLM_MIN_INTERVAL = 0
    CONOCIMIENTO_DIR = KB


class Msg:
    def __init__(self, content=None, tool_calls=None):
        self.content, self.tool_calls = content, tool_calls

    def model_dump(self, exclude_none=True):
        d = {"role": "assistant", "content": self.content}
        if self.tool_calls:
            d["tool_calls"] = [{"id": c.id, "type": "function",
                                "function": {"name": c.function.name, "arguments": c.function.arguments}}
                               for c in self.tool_calls]
        return {k: v for k, v in d.items() if v is not None}


def _llamada(nombre, args, n=[0]):
    n[0] += 1
    return NS(id=f"c{n[0]}", function=NS(name=nombre, arguments=json.dumps(args)))


def _resp(llamadas=None, texto=None):
    return NS(choices=[NS(message=Msg(texto, llamadas), finish_reason="tool_calls" if llamadas else "stop")],
              usage=NS(prompt_tokens=200, completion_tokens=40))


def probar_base():
    kb = conocimiento.BaseConocimiento(KB)
    assert kb.resumen()["documentos"] >= 25, kb.resumen()
    r = kb.buscar("escalamiento a Rectorado de CAPAs en ROJO")
    assert r and any("GB6" in x["documento"] for x in r), [x["documento"] for x in r]
    r = kb.buscar("CAPA-26-004-04 cuentas genéricas TES-GEN")
    assert any("FOR-CAPA-04" in x["documento"] or "REG-NC" in x["documento"] for x in r), [x["documento"] for x in r]
    t = kb.consultar_capas()
    assert t["total_bitacora"] == 18 and t["presupuesto_total_soles"] == 291200, t
    v = kb.consultar_capas(vencidas_al="2026-12-08")
    assert v["coincidencias"] == 12, v["coincidencias"]  # 12 ROJO vencidas (GB6-REG-CAPA-01)
    tes = kb.consultar_capas(responsable="tesorería")
    assert {c["capa"] for c in tes["capas"]} == {"CAPA-26-004-04", "CAPA-26-004-15"}, tes["capas"]
    assert len(kb.hallazgos()) == 8
    assert kb.leer("GB6-PRC-NC-01")["texto"].startswith("UNIVERSIDAD")
    print("base de conocimiento OK:", kb.resumen())


def main():
    probar_base()
    app = create_app(ConfigPrueba)
    routes.lanzar_en_segundo_plano = lambda _app, f, *a: f(*a)  # el agente responde en la misma petición

    recibidos = []

    def guion_consultor():
        # 1.ª pregunta: usa dos herramientas y responde con una tabla
        yield _resp([_llamada("consultar_capas", {"solo_vencidas": True}),
                     _llamada("buscar_documentos", {"consulta": "escalamiento Rectorado ROJO"})])
        yield _resp(texto="Hay **12 CAPAs vencidas** [GB6-REG-NC-01].\n\n| CAPA | RAG |\n|---|---|\n"
                          "| CAPA-26-004-04 | ROJO |\n\n<script>alert(1)</script>")
        # 2.ª pregunta (con historial): consulta el ciclo vinculado
        yield _resp([_llamada("estado_remedia", {})])
        yield _resp(texto="El ciclo vinculado tiene 8 brechas y aún no tiene planes.")
        # 3.ª: el proveedor falla -> el chat muestra el error sin romperse
        raise motor_compat.AgenteDetenido("Cuota del plan gratuito agotada (429).")

    guion = guion_consultor()

    def falso(self):
        assert self.nombre == "consultor"
        recibidos.append(list(self.mensajes))
        return next(guion)

    motor_compat.AgenteCompatOpenAI._llamar_modelo = falso

    cli = app.test_client()
    with cli.session_transaction() as s:
        s["usuario"], s["csrf"] = "admin", "tok"

    # ---- caso UNSA
    r = cli.post("/organizaciones/demo-unsa", data={"csrf": "tok"})
    assert r.status_code == 302, r.status_code
    with app.app_context():
        ev = Evaluacion.query.order_by(Evaluacion.id.desc()).first()
        codigos = sorted(b.codigo for b in ev.resultados)
        assert codigos == [f"H-0{i}" for i in range(1, 9)], codigos
        estados = {b.codigo: b.estado for b in ev.resultados}
        assert [k for k, v in estados.items() if v == "P"] == ["H-03", "H-05", "H-07"], estados
        assert all(b.control_id for b in ev.resultados), "cada hallazgo debe mapear a un control"
        assert {b.codigo: b.riesgo for b in ev.resultados}["H-02"] == "Alto"
        ev_id = ev.id
    assert cli.get(f"/ciclos/{ev_id}").status_code == 200
    # mismo reporte otra vez: no crea ciclo nuevo salvo confirmación
    with app.app_context():
        n_ciclos = Evaluacion.query.count()
    r = cli.post("/organizaciones/demo-unsa", data={"csrf": "tok"})
    assert r.headers["Location"].endswith(f"/ciclos/{ev_id}"), r.headers["Location"]
    with app.app_context():
        assert Evaluacion.query.count() == n_ciclos, "el duplicado no debe crear ciclo"
    cli.post("/organizaciones/demo-unsa", data={"csrf": "tok", "confirmar_duplicado": "1"})
    with app.app_context():
        assert Evaluacion.query.count() == n_ciclos + 1
        # el chat puede consultar cualquier ciclo aunque la conversación no esté vinculada
        from app.agentes.chat import estado_remedia
        from app.agentes.motor import Contexto
        c = Contexto(None, "consultor", {"registro": [], "fuentes": [], "evaluacion_id": None})
        assert estado_remedia(c, ciclo=ev_id)["ciclo"] == ev_id
        lista = estado_remedia(c)
        assert lista["error"] and any(x["ciclo"] == ev_id for x in lista["ciclos_disponibles"])
    print("caso UNSA OK: 8 brechas H-01…H-08 (5 NC, 3 P) · duplicado detectado · chat consulta cualquier ciclo")

    # ---- chat: pantalla, 1.ª pregunta sin ciclo
    assert cli.get("/chat").status_code == 200
    d = cli.post("/chat/enviar", data={"texto": "¿Cuántas CAPAs están vencidas?"},
                 headers={"X-CSRF-Token": "tok"}).get_json()
    resp = d["mensajes"][-1]
    assert resp["estado"] == "listo", resp
    assert [h["nombre"] for h in resp["herramientas"]] == ["consultar_capas", "buscar_documentos"]
    assert "GB6-REG-NC-01_Bitacora_CAPA_UNSA_2026" in resp["fuentes"], resp["fuentes"]
    assert "<table>" in resp["html"] and "<script>" not in resp["html"], resp["html"]
    resultado_tool = json.loads(next(m for m in recibidos[1] if m.get("role") == "tool")["content"])
    assert resultado_tool["coincidencias"] >= 12  # el agente recibió el conteo calculado por código
    conv_id = d["id"]

    # ---- vincular ciclo y 2.ª pregunta: debe llegar el historial y la herramienta debe ver el ciclo
    cli.post(f"/chat/{conv_id}/ciclo", data={"ciclo_id": ev_id}, headers={"X-CSRF-Token": "tok"})
    d = cli.post("/chat/enviar", data={"texto": "¿Y el ciclo de Remedia?", "conversacion_id": conv_id},
                 headers={"X-CSRF-Token": "tok"}).get_json()
    assert d["mensajes"][-1]["estado"] == "listo"
    historial = [m["content"] for m in recibidos[2] if m["role"] in ("user", "assistant")]
    assert historial[0] == "¿Cuántas CAPAs están vencidas?" and "12 CAPAs" in historial[1], historial
    tool2 = json.loads(next(m for m in recibidos[3] if m.get("role") == "tool")["content"])
    assert tool2["ciclo"] == ev_id and len(tool2["brechas"]) == 8, tool2

    # ---- 3.ª pregunta: error del proveedor
    d = cli.post("/chat/enviar", data={"texto": "Otra", "conversacion_id": conv_id},
                 headers={"X-CSRF-Token": "tok"}).get_json()
    assert d["mensajes"][-1]["estado"] == "error" and "429" in d["mensajes"][-1]["texto"]
    # ---- Reintentar (p. ej. tras cambiar la API key): misma pregunta, sin duplicarla en la conversación
    fallido = d["mensajes"][-1]["id"]
    assert cli.post(f"/chat/mensajes/{d['mensajes'][1]['id']}/reintentar",
                    headers={"X-CSRF-Token": "tok"}).status_code == 400  # una respuesta correcta no se reintenta
    guion = iter([_resp(texto="Respuesta tras reintentar.")])
    d = cli.post(f"/chat/mensajes/{fallido}/reintentar", headers={"X-CSRF-Token": "tok"}).get_json()
    assert d["mensajes"][-1]["id"] == fallido and d["mensajes"][-1]["estado"] == "listo", d["mensajes"][-1]
    assert d["mensajes"][-1]["texto"] == "Respuesta tras reintentar." and len(d["mensajes"]) == 6
    assert recibidos[-1][-1]["content"] == "Otra"  # se repitió la misma pregunta

    # ---- CSRF, exportación y persistencia
    assert cli.post("/chat/enviar", data={"texto": "x"}).status_code == 400
    assert cli.get(f"/chat/{conv_id}/exportar.json").status_code == 200
    with app.app_context():
        from app.extensions import db
        conv = db.session.get(Conversacion, conv_id)
        # 4 llamadas de las dos primeras preguntas + 1 del reintento (200 tokens de entrada cada una)
        assert len(conv.mensajes) == 6 and conv.tokens_entrada == 1000, (len(conv.mensajes), conv.tokens_entrada)
        assert MensajeChat.query.filter_by(estado="pendiente").count() == 0
    print("chat OK: herramientas, fuentes, historial, ciclo vinculado, error del proveedor y escape de HTML")


def test_chat_offline():
    main()


if __name__ == "__main__":
    main()
    print("TODO OK")
