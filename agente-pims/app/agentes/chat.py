"""Agente Consultor CAPA (chat): responde preguntas del Grupo B6 sobre no conformidades y acciones correctivas del
SGPI de la UNSA, con base en docs/docs_para_modelo y, si la conversación tiene un ciclo vinculado, en los planes
vivos de Remedia.

Mismo principio que los demás agentes: el modelo redacta, las herramientas buscan y cuentan. Las cifras (cuántas
CAPAs vencidas, presupuesto, avance) salen de `consultar_capas`, no del modelo.
"""
import json
import logging
import re
from datetime import date

from flask import current_app

from .. import calculos, conocimiento
from ..extensions import db
from ..models import Conversacion, Evaluacion, MensajeChat
from .herramientas import H_REFERENCIA
from .motor import AgenteDetenido, Contexto, Herramienta
from .motor_compat import crear_agente

log = logging.getLogger(__name__)

PROMPT = """Eres el **Consultor CAPA de Remedia**, el agente del Grupo B6 (Acciones Correctivas) del Sistema de Gestión
de Privacidad de la Información (SGPI) de la Universidad Nacional de San Agustín de Arequipa (UNSA). Hoy es {hoy}.

## Tu tema
No conformidades, correcciones y acciones correctivas (ISO/IEC 27701:2025 cl. 10.2 y control A.3.16), mejora continua
(cl. 10.1), análisis de causa raíz (5 porqués), verificación de eficacia, semáforo RAG, escalamiento a Rectorado, la
bitácora CAPA de la auditoría AUD-2026-004 y el uso del agente Remedia. Marco legal: Ley N.° 29733 y D.S. 016-2024-JUS.

## Cómo trabajas
1. Antes de afirmar un hecho de la UNSA, consúltalo con tus herramientas: `buscar_documentos` (y `leer_documento` si
   necesitas el contexto completo), `consultar_capas` para cifras y listas de la bitácora, `ver_hallazgos` para los
   hallazgos y su causa raíz, `estado_remedia` para los ciclos de Remedia (el vinculado a la conversación o cualquier otro indicando `ciclo`;
   sin ciclo vinculado ni indicado, lista los ciclos disponibles con su origen).
2. **No calcules ni cuentes tú**: usa los totales que devuelve `consultar_capas` (coincidencias, por_rag,
   presupuesto_total_soles, avance_promedio).
3. Cita la fuente entre corchetes con el código del documento, p. ej. [GB6-PRC-NC-01] o [GB6-REG-NC-01]. Si algo no
   consta en la base documental, dilo ("no consta en los documentos disponibles") y no lo inventes.
4. Cuando evalúes o propongas acciones aplica los criterios del skill acciones-correctivas: la causa raíz no puede ser
   "error humano" ni "falta de presupuesto"; distingue corrección (contiene) de acción correctiva (elimina la causa);
   toda acción tiene un responsable, plazo según riesgo (Alto ≤ 90 días, Medio ≤ 180, Bajo ≤ 365), evidencia de
   cierre e indicador de eficacia; no hay cierre sin evidencia ni eficacia sin medición.
5. Si la pregunta es de otro grupo (riesgos GB1, documentos GB2, auditoría GB3, incidentes GB4, procesos GB5, derechos
   ARCO GB7, indicadores GB8), responde solo lo que se relaciona con acciones correctivas e indica qué grupo o
   documento lo gestiona. Si está fuera del SGPI, dilo en una línea y reconduce al tema.

## Forma de responder
- Español claro y directo. Empieza por la respuesta; luego el detalle. Usa tablas Markdown para listas de CAPAs.
- Sé breve: no repitas documentos enteros.
- Los datos del caso son sintéticos (académicos). No das asesoría legal vinculante. No pidas ni expongas datos
  personales de titulares.
"""

DESCRIPCION_ESTADO = ("Devuelve el tablero y los planes del ciclo de Remedia indicado en `ciclo` o, si se omite, del "
                      "vinculado a la conversación; sin ninguno, lista los ciclos disponibles (origen, planes). "
                      "(o el detalle de un plan si se indica su código).")


# ======================================================================= herramientas
def _fuente(ctx, doc_id: str):
    if doc_id and doc_id not in ctx.datos["fuentes"]:
        ctx.datos["fuentes"].append(doc_id)


def buscar_documentos(ctx, consulta: str, documento: str = "", max_resultados: int = 5):
    res = conocimiento.base().buscar(consulta, max(1, min(int(max_resultados or 5), 8)), documento)
    for r in res:
        _fuente(ctx, r["documento"])
    if not res:
        return {"resultados": [], "nota": "Sin coincidencias. Reformula con otras palabras o usa listar_documentos."}
    return {"resultados": res}


def leer_documento(ctx, documento: str, desde: int = 0):
    r = conocimiento.base().leer(documento, desde)
    if not r:
        return {"error": True, "mensaje": "Documento no encontrado. Usa listar_documentos para ver los códigos."}
    _fuente(ctx, r["documento"])
    return r


def listar_documentos(ctx):
    return {"documentos": conocimiento.base().catalogo()}


def consultar_capas(ctx, rag: str = "", estado: str = "", responsable: str = "", hallazgo: str = "",
                    texto: str = "", solo_vencidas: bool = False):
    _fuente(ctx, "GB6-REG-NC-01_Bitacora_CAPA_UNSA_2026")
    return conocimiento.base().consultar_capas(rag, estado, responsable, hallazgo, texto,
                                               date.today().isoformat() if solo_vencidas else "")


def ver_hallazgos(ctx):
    _fuente(ctx, "GB3-INF-AUD-01-v10.00")
    return {"auditoria": "AUD-2026-004", "hallazgos": conocimiento.base().hallazgos()}


def estado_remedia(ctx, codigo_plan: str = "", ciclo: int = 0):
    ev = db.session.get(Evaluacion, int(ciclo or 0) or ctx.datos.get("evaluacion_id") or 0)
    if not ev:
        ciclos = [{"ciclo": e.id, "origen": e.informe_origen or e.origen, "fecha_inicio": str(e.fecha_inicio),
                   "estado": e.estado, "brechas": len(e.resultados), "planes": len(e.planes)}
                  for e in Evaluacion.query.order_by(Evaluacion.id.desc()).limit(20)]
        return {"error": True, "mensaje": (f"No existe el ciclo {ciclo}. " if ciclo else "")
                + "Indica `ciclo` con uno de los disponibles.", "ciclos_disponibles": ciclos}
    _fuente(ctx, f"Remedia ciclo #{ev.id}")
    if codigo_plan:
        p = next((x for x in ev.planes if x.codigo.lower() == codigo_plan.strip().lower()), None)
        if not p:
            return {"error": True, "mensaje": f"No existe {codigo_plan}. Planes: {[x.codigo for x in ev.planes]}"}
        return {"codigo": p.codigo, "tipo": p.tipo, "titulo": p.titulo, "riesgo": p.riesgo, "estado": p.estado,
                "version": p.version, "brechas": [f"{b.codigo}: {b.hallazgo}" for b in p.brechas],
                "contencion": p.contencion, "causa_categoria": p.causa_categoria, "causa": p.causa,
                "porques": p.porques, "indicador": p.indicador, "meta": p.meta,
                "vencido": calculos.plan_vencido(p),
                "semaforo_rag": calculos.rag_plan(p)[0], "motivo_rag": calculos.rag_plan(p)[1],
                "presupuesto_soles": calculos.presupuesto_plan(p), "nc_similares": p.nc_similares or None,
                "reincidencia_de": p.reincidencia_de or None, "cambios_sgpi": p.cambios_sgpi or None,
                "escalado_a_rectorado": str(p.escalado) if p.escalado else None, "escalamiento": p.escalamiento or None,
                "acciones": [{"descripcion": a.descripcion, "responsable": a.responsable,
                              "fecha_limite": str(calculos.fecha_limite(p, a)),
                              "evidencia_cierre": a.evidencia_cierre, "estado": a.estado,
                              "presupuesto_soles": a.presupuesto,
                              "evidencia_presentada": a.evidencia_presentada} for a in p.acciones],
                "dictamen": p.dictamen, "medicion": p.medicion}
    return {"ciclo": ev.id, "organizacion": ev.organizacion.nombre, "estado_ciclo": ev.estado,
            "informe_origen": ev.informe_origen, "fecha_inicio": str(ev.fecha_inicio),
            "procedimiento": ev.procedimiento or None,
            "tablero": calculos.tablero(ev),
            "brechas": [{"codigo": r.codigo, "estado": r.estado, "riesgo": r.riesgo, "hallazgo": r.hallazgo[:200],
                         "planes": [p.codigo for p in r.planes]} for r in ev.resultados],
            "planes": [{"codigo": p.codigo, "tipo": p.tipo, "titulo": p.titulo, "riesgo": p.riesgo,
                        "estado": p.estado, "causa_categoria": p.causa_categoria,
                        "semaforo_rag": calculos.rag_plan(p)[0], "presupuesto_soles": calculos.presupuesto_plan(p),
                        "escalado": str(p.escalado) if p.escalado else None,
                        "acciones_abiertas": sum(a.estado != "Cerrada" for a in p.acciones)} for p in ev.planes]}


HERRAMIENTAS_CHAT = [
    Herramienta("buscar_documentos",
                "Busca en la base documental del Grupo B6 (procedimientos, bitácora CAPA, auditoría AUD-2026-004, "
                "actas, plan de cierre, informe de eficacia, exportes del sistema PIMS). Devuelve fragmentos con el "
                "código del documento para citarlo.",
                {"type": "object", "properties": {
                    "consulta": {"type": "string", "description": "Palabras clave o códigos (p. ej. 'escalamiento "
                                                                 "Rectorado ROJO', 'CAPA-26-004-04')"},
                    "documento": {"type": "string", "description": "Opcional: limitar a un documento (código)"},
                    "max_resultados": {"type": "integer", "description": "1 a 8 (por defecto 5)"}},
                 "required": ["consulta"]}, buscar_documentos),
    Herramienta("leer_documento", "Lee el texto de un documento por su código, desde un carácter (6000 por llamada).",
                {"type": "object", "properties": {"documento": {"type": "string"}, "desde": {"type": "integer"}},
                 "required": ["documento"]}, leer_documento),
    Herramienta("listar_documentos", "Lista los documentos disponibles con su código, título y para qué sirven.",
                {"type": "object", "properties": {}}, listar_documentos),
    Herramienta("consultar_capas",
                "Filtra la bitácora CAPA de AUD-2026-004 y devuelve las CAPAs con totales calculados (conteo por RAG "
                "y estado, presupuesto, avance promedio). Úsala para cualquier cifra o lista de CAPAs.",
                {"type": "object", "properties": {
                    "rag": {"type": "string", "description": "ROJO | ÁMBAR | VERDE"},
                    "estado": {"type": "string", "description": "ABIERTA | EN CURSO | VENCIDA | CERRADA"},
                    "responsable": {"type": "string", "description": "Nombre, área o correo (parcial)"},
                    "hallazgo": {"type": "string", "description": "H-01 … H-08"},
                    "texto": {"type": "string", "description": "Palabras que deben aparecer en la CAPA"},
                    "solo_vencidas": {"type": "boolean", "description": "Plazo anterior a hoy y sin cierre"}}},
                consultar_capas),
    Herramienta("ver_hallazgos", "Hallazgos de la auditoría AUD-2026-004 con clasificación, cláusula, evidencia y "
                                 "el análisis de 5 porqués validado.",
                {"type": "object", "properties": {}}, ver_hallazgos),
    Herramienta("estado_remedia", DESCRIPCION_ESTADO,
                {"type": "object", "properties": {
                    "codigo_plan": {"type": "string", "description": "p. ej. CAPA-26-004-R03"},
                    "ciclo": {"type": "integer", "description": "Número del ciclo; omítelo para el vinculado"}}},
                estado_remedia),
    H_REFERENCIA,
]


# ======================================================================= ejecución
def _historial(conv: Conversacion, hasta_id: int) -> list[dict]:
    """Pares pregunta-respuesta previos y completos (los roles deben alternar)."""
    previos = [m for m in conv.mensajes if m.id < hasta_id]
    pares = []
    for i, m in enumerate(previos):
        if m.rol == "user" and i + 1 < len(previos) and previos[i + 1].rol == "assistant" \
                and previos[i + 1].estado == "listo":
            pares += [{"role": "user", "content": m.texto}, {"role": "assistant", "content": previos[i + 1].texto}]
    return pares[-current_app.config["CHAT_HISTORIAL"]:]


def responder(mensaje_id: int):
    """Genera la respuesta del mensaje de asistente `mensaje_id` (creado en estado pendiente)."""
    msg = db.session.get(MensajeChat, mensaje_id)
    conv = msg.conversacion
    pregunta = next((m for m in reversed(conv.mensajes) if m.id < msg.id and m.rol == "user"), None)
    msg.estado = "procesando"
    db.session.commit()
    ctx = Contexto(None, "consultor", {"registro": [], "fuentes": [], "evaluacion_id": conv.evaluacion_id})
    try:
        if pregunta is None:
            raise AgenteDetenido("No hay pregunta que responder.")
        prompt = PROMPT.format(hoy=date.today().isoformat())
        if conv.evaluacion_id:
            prompt += (f"\nLa conversación está vinculada al ciclo #{conv.evaluacion_id} de Remedia: usa "
                       "estado_remedia para los planes vivos.\n")
        agente = crear_agente("consultor", prompt, HERRAMIENTAS_CHAT, current_app.config["CHAT_MAX_TURNOS"])
        agente.mensajes.extend(_historial(conv, pregunta.id))
        texto = agente.ejecutar(ctx, pregunta.texto)
        msg.texto = texto or "El agente no devolvió texto. Reformule la pregunta."
        msg.estado = "listo"
        conv.tokens_entrada = (conv.tokens_entrada or 0) + agente.tokens["entrada"]
        conv.tokens_salida = (conv.tokens_salida or 0) + agente.tokens["salida"]
    except AgenteDetenido as e:
        db.session.rollback()
        msg.texto, msg.estado = f"No pude responder: {e}", "error"
    except Exception as e:  # noqa: BLE001 - el error se muestra en el chat
        log.exception("Fallo del chat")
        db.session.rollback()
        msg.texto, msg.estado = f"Error interno: {type(e).__name__}: {e}", "error"
    msg.herramientas = ctx.datos["registro"]
    msg.fuentes = ctx.datos["fuentes"]
    db.session.commit()


def titulo_de(texto: str) -> str:
    t = re.sub(r"\s+", " ", texto).strip()
    return t[:70] + ("…" if len(t) > 70 else "")


def exportar_json(conv: Conversacion) -> str:
    return json.dumps({"id": conv.id, "titulo": conv.titulo, "ciclo": conv.evaluacion_id,
                       "mensajes": [m.to_dict() for m in conv.mensajes]}, ensure_ascii=False, indent=1)
