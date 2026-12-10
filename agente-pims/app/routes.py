import hmac
import secrets
from functools import wraps

import markdown as md
from flask import (Blueprint, Response, abort, current_app, flash, jsonify, redirect, render_template, request,
                   send_from_directory, session, url_for)

from datetime import date

from . import calculos, importador, informe
from .agentes.orquestador import ejecutar_flujo, ejecutar_verificacion, lanzar_en_segundo_plano
from .catalogo import DOMINIOS
from .extensions import db
from .models import (Control, Conversacion, Evaluacion, Evidencia, MensajeChat, Organizacion, PlanAccion,
                     ResultadoControl, SeguimientoPlan, Tratamiento)

bp = Blueprint("web", __name__)
EN_CURSO = ("evaluando", "validando", "remediando")


# ---------------------------------------------------------------- seguridad
def login_requerido(f):
    @wraps(f)
    def envoltura(*a, **kw):
        if not session.get("usuario"):
            return redirect(url_for("web.login", siguiente=request.path))
        return f(*a, **kw)
    return envoltura


@bp.app_context_processor
def inyectar():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return {"csrf_token": session["csrf"], "semaforo": calculos.semaforo, "DOMINIOS": DOMINIOS}


@bp.before_app_request
def verificar_csrf():
    if request.method == "POST":
        token = request.form.get("csrf") or request.headers.get("X-CSRF-Token", "")
        if not hmac.compare_digest(token, session.get("csrf", "")):
            abort(400, "Token CSRF inválido")


@bp.route("/salud")
def salud():
    db.session.execute(db.text("SELECT 1"))
    return {"ok": True}


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        cfg = current_app.config
        ok_u = hmac.compare_digest(request.form.get("usuario", ""), cfg["ADMIN_USER"])
        ok_p = hmac.compare_digest(request.form.get("clave", ""), cfg["ADMIN_PASSWORD"])
        if ok_u and ok_p:
            session.clear()
            session["usuario"] = cfg["ADMIN_USER"]
            destino = request.args.get("siguiente", "")
            return redirect(destino if destino.startswith("/") and not destino.startswith("//") else url_for("web.inicio"))
        flash("Credenciales incorrectas", "error")
    return render_template("login.html")


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("web.login"))


# ---------------------------------------------------------------- organizaciones
@bp.route("/")
@login_requerido
def inicio():
    """Remedia trabaja solo con la UNSA: el inicio es la página de la universidad."""
    from .cli import organizacion_unsa
    org = organizacion_unsa()
    return render_template("org_detalle.html", org=org, n_casillas=len(calculos.casillas_esperadas(org)),
                           tablero=calculos.tablero)


def _solo_unsa():
    flash("Remedia está configurado exclusivamente para la UNSA (Grupo B6); no se crean otras organizaciones.", "error")
    return redirect(url_for("web.inicio"))


@bp.route("/organizaciones/nueva", methods=["GET", "POST"])
@login_requerido
def org_nueva():
    return _solo_unsa()
    if request.method == "POST":  # noqa: F841 (formulario genérico conservado, deshabilitado)
        f = request.form
        org = Organizacion(nombre=f["nombre"].strip(), sector=f["sector"].strip(), tamano=f.get("tamano", ""),
                           rol=f.get("rol", "responsable"), alcance=f.get("alcance") or "Toda la organización",
                           descripcion=f.get("descripcion", ""))
        db.session.add(org)
        db.session.commit()
        return redirect(url_for("web.org_detalle", org_id=org.id))
    return render_template("org_form.html")


@bp.route("/organizaciones/demo", methods=["POST"])
@login_requerido
def org_demo():
    """Caso ficticio NovaSalud: deshabilitado, Remedia trabaja solo con la UNSA."""
    return _solo_unsa()
    from .cli import crear_demo_novasalud, importar_informe_demo
    org = crear_demo_novasalud()
    ev = importar_informe_demo(org)
    flash("Caso demo NovaSalud (ficticio) creado con las brechas del informe de Priva.", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/organizaciones/demo-unsa", methods=["POST"])
@login_requerido
def org_demo_unsa():
    """Nuevo ciclo de la UNSA con los 8 hallazgos de la auditoría AUD-2026-004 (sintético)."""
    from .cli import importar_informe_unsa, organizacion_unsa
    ev = importar_informe_unsa(organizacion_unsa())
    if (dup := _rechazar_duplicado(ev)):
        return dup
    flash("Nuevo ciclo con los 8 hallazgos de AUD-2026-004. Revise el estado de cada uno y genere los planes.", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/organizaciones/<int:org_id>")
@login_requerido
def org_detalle(org_id):
    org = db.get_or_404(Organizacion, org_id)
    return render_template("org_detalle.html", org=org, n_casillas=len(calculos.casillas_esperadas(org)),
                           tablero=calculos.tablero)


@bp.route("/organizaciones/<int:org_id>/eliminar", methods=["POST"])
@login_requerido
def org_eliminar(org_id):
    org = db.get_or_404(Organizacion, org_id)
    db.session.delete(org)
    db.session.commit()
    flash("Organización eliminada.", "ok")
    return redirect(url_for("web.inicio"))


@bp.route("/organizaciones/<int:org_id>/tratamientos", methods=["POST"])
@login_requerido
def tratamiento_nuevo(org_id):
    org = db.get_or_404(Organizacion, org_id)
    f = request.form
    org.tratamientos.append(Tratamiento(
        nombre=f["nombre"], finalidad=f.get("finalidad", ""), titulares=f.get("titulares", ""),
        categorias_datos=f.get("categorias_datos", ""), datos_sensibles=bool(f.get("datos_sensibles")),
        base_legal=f.get("base_legal", ""), encargados=f.get("encargados", ""),
        transferencia_internacional=bool(f.get("transferencia_internacional")),
        conservacion=f.get("conservacion", ""), sistema=f.get("sistema", ""),
        inscrito_rnpdp=f.get("inscrito_rnpdp", "desconocido")))
    db.session.commit()
    return redirect(url_for("web.org_detalle", org_id=org_id) + "#tratamientos")


@bp.route("/tratamientos/<int:t_id>/eliminar", methods=["POST"])
@login_requerido
def tratamiento_eliminar(t_id):
    t = db.get_or_404(Tratamiento, t_id)
    org_id = t.organizacion_id
    db.session.delete(t)
    db.session.commit()
    return redirect(url_for("web.org_detalle", org_id=org_id) + "#tratamientos")


@bp.route("/organizaciones/<int:org_id>/evidencias", methods=["POST"])
@login_requerido
def evidencia_nueva(org_id):
    org = db.get_or_404(Organizacion, org_id)
    f = request.form
    org.evidencias.append(Evidencia(titulo=f["titulo"], tipo=f.get("tipo", "declaración"),
                                    contenido=f.get("contenido", "")))
    db.session.commit()
    return redirect(url_for("web.org_detalle", org_id=org_id) + "#evidencias")


@bp.route("/evidencias/<int:e_id>/eliminar", methods=["POST"])
@login_requerido
def evidencia_eliminar(e_id):
    e = db.get_or_404(Evidencia, e_id)
    org_id = e.organizacion_id
    db.session.delete(e)
    db.session.commit()
    return redirect(url_for("web.org_detalle", org_id=org_id) + "#evidencias")


# ---------------------------------------------------------------- ciclos de remediación
def _ciclo_en_curso(org):
    return any(e.estado in EN_CURSO for e in org.evaluaciones)


@bp.route("/organizaciones/<int:org_id>/importar", methods=["POST"])
@login_requerido
def importar(org_id):
    """Entrada A1: brechas del informe de evaluación (pegado o archivo .md)."""
    org = db.get_or_404(Organizacion, org_id)
    texto = request.form.get("texto", "")
    archivo = request.files.get("archivo")
    nombre = request.form.get("nombre_informe", "").strip()
    if archivo and archivo.filename:
        texto = archivo.read().decode("utf-8", errors="replace")
        nombre = nombre or archivo.filename
    if not importador.extraer_tabla_brechas(texto):
        flash("No se encontró una tabla de brechas (columnas Brecha y Riesgo). Pegue la sección 5 del informe.",
              "error")
        return redirect(url_for("web.org_detalle", org_id=org_id))
    ev = _nuevo_ciclo(org, "importado", nombre or "Informe pegado", request.form.get("fecha_inicio"))
    if "UNSA" in org.nombre:
        ev.procedimiento, ev.prefijo_capa = calculos.PROC_UNSA, f"CAPA-{date.today():%y}-R"
        db.session.commit()
    n = importador.importar_brechas(ev, texto)
    if (dup := _rechazar_duplicado(ev)):
        return dup
    flash(f"Se importaron {n} brechas. Revise su estado y pulse «Generar planes con Remedia».", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/organizaciones/<int:org_id>/importar-xlsx", methods=["POST"])
@login_requerido
def importar_xlsx(org_id):
    """Entrada A1 desde los exportes .xlsx del sistema PIMS: auditorías (GB3) o incidentes (GB4)."""
    from . import importador_xlsx as ix
    org = db.get_or_404(Organizacion, org_id)
    destino = url_for("web.org_detalle", org_id=org_id)
    archivo = request.files.get("archivo_xlsx")
    if not (archivo and archivo.filename.lower().endswith(".xlsx")):
        flash("Suba el reporte .xlsx exportado del sistema PIMS (auditorías o incidentes).", "error")
        return redirect(destino)
    try:
        exp = ix.leer_exporte(archivo.read())
    except Exception as e:  # archivo dañado o no es xlsx
        flash(f"No se pudo leer el archivo: {e}", "error")
        return redirect(destino)
    f = request.form
    if exp["tipo"] == "auditorias":
        lista = ix.auditorias(exp)
        codigo = f.get("auditoria", "").strip().upper() or ix.auditoria_por_defecto(lista)
        aud = next((a for a in lista if a["codigo"] == codigo), None)
        if not aud:
            flash(f"La auditoría {codigo} no está en el reporte. Disponibles: "
                  + ", ".join(f"{a['codigo']} ({a['hallazgos']})" for a in lista), "error")
            return redirect(destino)
        brechas = ix.hallazgos_auditoria(exp, codigo)
        origen = f"{codigo} – {aud['nombre']} (exporte PIMS {exp['meta'].get('fecha de generación', '')})"
        otras = [a["codigo"] for a in lista if a["codigo"] != codigo]
    elif exp["tipo"] == "incidentes":
        brechas = ix.hallazgos_incidentes(exp, solo_abiertos=bool(f.get("solo_abiertos")),
                                          solo_datos_personales=bool(f.get("solo_datos_personales")))
        codigo, otras = "", []
        origen = f"Reporte de incidentes GB4 (exporte PIMS {exp['meta'].get('fecha de generación', '')})"
    else:
        flash("El archivo no es un reporte de auditorías ni de incidentes del PIMS.", "error")
        return redirect(destino)
    if not brechas:
        flash("El reporte no tiene hallazgos que importar con los filtros elegidos.", "error")
        return redirect(destino)
    ev = _nuevo_ciclo(org, "importado", origen[:300], f.get("fecha_inicio"))
    if f.get("aplicar_gb6"):
        ev.procedimiento, ev.prefijo_capa = calculos.PROC_UNSA, ix.prefijo_capa(codigo)
        db.session.commit()
    n = ix.crear_brechas(ev, brechas)
    if (dup := _rechazar_duplicado(ev)):
        return dup
    flash(f"Se importaron {n} hallazgos de {codigo or 'incidentes'}"
          + (f" (el reporte también trae: {', '.join(otras[:6])}{'…' if len(otras) > 6 else ''})" if otras else "")
          + ". Revise su estado y pulse «Generar planes con Remedia».", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


def _firma(ev) -> frozenset:
    return frozenset((r.codigo, " ".join((r.hallazgo or "").split())) for r in ev.resultados)


def _rechazar_duplicado(ev):
    """Si el ciclo recién importado tiene exactamente los mismos hallazgos que otro de la organización y el usuario
    no marcó «importar de todos modos», se descarta y se devuelve la redirección con el aviso."""
    if request.form.get("confirmar_duplicado"):
        return None
    firma = _firma(ev)
    previo = next((e for e in ev.organizacion.evaluaciones if e.id != ev.id and _firma(e) == firma), None)
    if not previo or not firma:
        return None
    db.session.delete(ev)
    db.session.commit()
    flash(f"Ese reporte ya se importó en el ciclo #{previo.id} ({previo.informe_origen or previo.origen}, "
          f"{len(previo.planes)} planes). No se creó un ciclo nuevo; si de verdad quiere repetirlo, marque "
          "«Importar aunque ya exista».", "error")
    return redirect(url_for("web.ciclo", ev_id=previo.id))


def _nuevo_ciclo(org, origen, informe_origen="", fecha_txt=None):
    try:
        inicio = date.fromisoformat(fecha_txt) if fecha_txt else date.today()
    except ValueError:
        inicio = date.today()
    ev = Evaluacion(organizacion_id=org.id, origen=origen, informe_origen=informe_origen, fecha_inicio=inicio)
    db.session.add(ev)
    db.session.commit()
    return ev


@bp.route("/organizaciones/<int:org_id>/evaluar", methods=["POST"])
@login_requerido
def evaluar(org_id):
    """Ruta opcional: el agente evaluador genera las brechas y luego Remedia planifica."""
    org = db.get_or_404(Organizacion, org_id)
    if _ciclo_en_curso(org):
        flash("Ya hay un agente trabajando para esta organización.", "error")
        return redirect(url_for("web.org_detalle", org_id=org_id))
    if not org.tratamientos:
        flash("El evaluador necesita el inventario de tratamientos.", "error")
        return redirect(url_for("web.org_detalle", org_id=org_id))
    ev = _nuevo_ciclo(org, "evaluador", "Autoevaluación PIMS – agente evaluador (skill evaluacion-pims)")
    if "UNSA" in org.nombre:
        ev.procedimiento, ev.prefijo_capa = calculos.PROC_UNSA, f"CAPA-{date.today():%y}-AE-R"
        db.session.commit()
    lanzar_en_segundo_plano(current_app._get_current_object(), ejecutar_flujo, ev.id)
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/ciclos/<int:ev_id>/planificar", methods=["POST"])
@login_requerido
def planificar(ev_id):
    ev = db.get_or_404(Evaluacion, ev_id)
    if ev.estado in EN_CURSO or (ev.planes and ev.estado != "error"):
        flash("Este ciclo ya tiene planes o un agente trabajando.", "error")
        return redirect(url_for("web.ciclo", ev_id=ev_id))
    ev.estado, ev.error = "remediando", None
    db.session.commit()
    lanzar_en_segundo_plano(current_app._get_current_object(), ejecutar_flujo, ev.id)
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/brechas/<int:r_id>/estado", methods=["POST"])
@login_requerido
def brecha_estado(r_id):
    r = db.get_or_404(ResultadoControl, r_id)
    if r.evaluacion.planes:
        flash("No se puede cambiar el estado de una brecha que ya tiene planes.", "error")
    elif request.form.get("estado") in ("NC", "P", "SE"):
        r.estado = request.form["estado"]
        db.session.commit()
    return redirect(url_for("web.ciclo", ev_id=r.evaluacion_id) + "#brechas")


@bp.route("/ciclos/<int:ev_id>")
@login_requerido
def ciclo(ev_id):
    ev = db.get_or_404(Evaluacion, ev_id)
    procesando = any(s.procesamiento in ("pendiente", "procesando") for p in ev.planes for s in p.seguimientos)
    activo = ev.estado in EN_CURSO or procesando
    return render_template("ciclo.html", ev=ev, en_curso=ev.estado in EN_CURSO, refrescar=activo,
                           brechas=informe.brechas_ordenadas(ev), t=calculos.tablero(ev),
                           fecha_limite=calculos.fecha_limite, vencido=calculos.plan_vencido, hoy=date.today(),
                           cronograma=informe.cronograma(ev), rag=calculos.rag_plan,
                           unsa=calculos.es_unsa(ev), pasos_gb6=calculos.PASOS_GB6,
                           presupuesto_plan=calculos.presupuesto_plan)


@bp.route("/evaluaciones/<int:ev_id>")
def evaluacion(ev_id):  # compatibilidad con enlaces anteriores
    return redirect(url_for("web.ciclo", ev_id=ev_id))


@bp.route("/ciclos/<int:ev_id>/traza")
@login_requerido
def traza(ev_id):
    ev = db.get_or_404(Evaluacion, ev_id)
    return render_template("traza.html", ev=ev, refrescar=ev.estado in EN_CURSO)


@bp.route("/ciclos/<int:ev_id>/informe.<fmt>")
@login_requerido
def descargar_informe(ev_id, fmt):
    return _documento(ev_id, fmt, informe.informe_brechas, "informe-brechas")


@bp.route("/ciclos/<int:ev_id>/plan.<fmt>")
@login_requerido
def descargar_plan(ev_id, fmt):
    return _documento(ev_id, fmt, informe.plan_acciones, "plan-acciones-correctivas")


@bp.route("/ciclos/<int:ev_id>/escalamiento.<fmt>")
@login_requerido
def descargar_escalamiento(ev_id, fmt):
    return _documento(ev_id, fmt, informe.comunicacion_escalamiento, "escalamiento-rectorado")


@bp.route("/ciclos/<int:ev_id>/escalamientos", methods=["POST"])
@login_requerido
def revisar_escalamientos(ev_id):
    """Paso 7 de GB6-PRC-NC-01: recalcula el semáforo y escala a Rectorado todo plan en ROJO (regla en código)."""
    from .agentes.orquestador import revisar_escalamientos as revisar
    ev = db.get_or_404(Evaluacion, ev_id)
    if not calculos.es_unsa(ev):
        flash("Este ciclo no aplica el procedimiento GB6-PRC-NC-01.", "error")
    else:
        nuevos = revisar(ev)
        flash(f"Escalados a Rectorado: {', '.join(nuevos)}." if nuevos
              else "No hay planes en ROJO pendientes de escalar.", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev_id) + "#planes")


def _documento(ev_id, fmt, generador, nombre):
    ev = db.get_or_404(Evaluacion, ev_id)
    texto = generador(ev)
    if fmt == "md":
        return Response(texto, mimetype="text/markdown; charset=utf-8",
                        headers={"Content-Disposition": f"attachment; filename={nombre}-{ev.id}.md"})
    if fmt == "html":
        cuerpo = md.markdown(texto, extensions=["tables"])
        return render_template("documento.html", cuerpo=cuerpo, ev=ev, titulo=nombre)
    abort(404)


# ---------------------------------------------------------------- seguimiento (flujo 2)
@bp.route("/planes/<int:plan_id>/seguimiento", methods=["POST"])
@login_requerido
def seguimiento(plan_id):
    """El responsable registra avance/evidencia/medición; el agente verificador lo dictamina."""
    plan = db.get_or_404(PlanAccion, plan_id)
    destino = url_for("web.ciclo", ev_id=plan.evaluacion_id) + f"#plan-{plan.id}"
    if any(s.procesamiento in ("pendiente", "procesando") for s in plan.seguimientos):
        flash(f"{plan.codigo}: ya hay un seguimiento en verificación.", "error")
        return redirect(destino)
    f = request.form
    evidencias = {str(a.id): f.get(f"evidencia_{a.id}", "").strip() for a in plan.acciones
                  if a.estado != "Cerrada" and f.get(f"evidencia_{a.id}", "").strip()}
    contencion = bool(f.get("contencion_ejecutada"))
    medicion = f.get("medicion", "").strip()
    if not (evidencias or contencion or medicion or f.get("comentario", "").strip()):
        flash("Registre al menos una evidencia, la contención, una medición o un comentario.", "error")
        return redirect(destino)
    try:
        fecha = date.fromisoformat(f.get("fecha") or date.today().isoformat())
    except ValueError:
        fecha = date.today()
    seg = SeguimientoPlan(plan_id=plan.id, fecha=fecha, contencion_ejecutada=contencion, evidencias=evidencias,
                          medicion=medicion, comentario=f.get("comentario", "").strip())
    db.session.add(seg)
    db.session.commit()
    lanzar_en_segundo_plano(current_app._get_current_object(), ejecutar_verificacion, seg.id)
    flash(f"{plan.codigo}: seguimiento enviado al agente verificador.", "ok")
    return redirect(destino)


# ---------------------------------------------------------------- API JSON
@bp.route("/api/ciclos/<int:ev_id>")
@bp.route("/api/evaluaciones/<int:ev_id>")
@login_requerido
def api_ciclo(ev_id):
    ev = db.get_or_404(Evaluacion, ev_id)
    return jsonify({
        "id": ev.id, "origen": ev.origen, "estado": ev.estado, "fase": ev.fase_detalle, "error": ev.error,
        "fecha_inicio": str(ev.fecha_inicio), "indice_global": ev.indice_global,
        "tokens": {"entrada": ev.tokens_entrada, "salida": ev.tokens_salida},
        "tablero": calculos.tablero(ev),
        "brechas": [r.to_dict() for r in ev.resultados],
        "planes": [{"codigo": p.codigo, "tipo": p.tipo, "titulo": p.titulo, "riesgo": p.riesgo,
                    "estado": p.estado, "version": p.version, "causa_categoria": p.causa_categoria,
                    "brechas": [b.codigo for b in p.brechas],
                    "seguimientos": [{"id": s.id, "fecha": str(s.fecha), "procesamiento": s.procesamiento,
                                      "estado_resultante": s.estado_resultante, "dictamen": s.dictamen}
                                     for s in p.seguimientos]} for p in ev.planes],
    })


@bp.route("/arquitectura")
@login_requerido
def arquitectura():
    """Diagramas de los entregables 2 y 3 (copiados por scripts/render_diagramas.py a static/diagramas)."""
    vista = request.args.get("vista", "arquitectura")
    if vista not in ("arquitectura", "estructura"):
        vista = "arquitectura"
    return render_template("arquitectura.html", vista=vista, ancho=2400 if vista == "arquitectura" else 1700)


@bp.route("/controles")
@login_requerido
def controles():
    return render_template("controles.html", controles=Control.query.order_by(Control.bloque, Control.id).all())


# ---------------------------------------------------------------- chat del Consultor CAPA
PREGUNTAS_SUGERIDAS = [
    "¿Qué pasos sigue la UNSA para tratar una no conformidad según GB6-PRC-NC-01?",
    "¿Cuántas CAPAs de AUD-2026-004 están vencidas y cuánto presupuesto comprometen?",
    "¿Qué CAPAs tiene a cargo Tesorería y en qué estado están?",
    "Analiza la causa raíz de la reincidencia de las cuentas TES-GEN-01/02 con 5 porqués.",
    "¿Qué causas registradas en la bitácora no cumplen el criterio de causa raíz sistémica?",
    "¿Cuándo se debe escalar una CAPA a Rectorado y qué se acordó en noviembre de 2026?",
    "¿Qué CAPAs 2024–2025 resultaron no eficaces en el muestreo y por qué?",
    "¿Qué prioridades de cierre recomiendas antes de la recertificación de diciembre de 2026?",
]


def _conv_json(conv):
    return {"id": conv.id, "titulo": conv.titulo, "ciclo": conv.evaluacion_id,
            "procesando": any(m.estado in ("pendiente", "procesando") for m in conv.mensajes),
            "tokens": {"entrada": conv.tokens_entrada or 0, "salida": conv.tokens_salida or 0},
            "mensajes": [dict(m.to_dict(), html=_md_seguro(m.texto) if m.rol == "assistant" else None)
                         for m in conv.mensajes]}


def _md_seguro(texto):
    """Markdown del agente a HTML, escapando primero cualquier HTML que traiga el texto."""
    from markupsafe import escape
    return md.markdown(str(escape(texto or "")), extensions=["tables", "sane_lists"])


@bp.route("/chat")
@bp.route("/chat/<int:conv_id>")
@login_requerido
def chat(conv_id=None):
    from . import conocimiento
    convs = Conversacion.query.order_by(Conversacion.id.desc()).limit(40).all()
    conv = db.get_or_404(Conversacion, conv_id) if conv_id else None
    ciclos = Evaluacion.query.order_by(Evaluacion.id.desc()).limit(30).all()
    return render_template("chat.html", convs=convs, conv=conv, ciclos=ciclos, sugeridas=PREGUNTAS_SUGERIDAS,
                           kb=conocimiento.base().resumen(), estado_inicial=_conv_json(conv) if conv else None,
                           ciclo_preseleccionado=request.args.get("ciclo", type=int))


@bp.route("/chat/enviar", methods=["POST"])
@login_requerido
def chat_enviar():
    """Crea (si hace falta) la conversación, guarda la pregunta y lanza al agente en segundo plano."""
    from .agentes.chat import responder, titulo_de
    texto = (request.form.get("texto") or "").strip()[:4000]
    conv_id = request.form.get("conversacion_id", type=int)
    if not texto:
        return jsonify({"error": "Escriba una pregunta."}), 400
    if conv_id:
        conv = db.get_or_404(Conversacion, conv_id)
        if any(m.estado in ("pendiente", "procesando") for m in conv.mensajes):
            return jsonify({"error": "El agente aún está respondiendo la pregunta anterior."}), 409
    else:
        ciclo = request.form.get("ciclo_id", type=int)
        conv = Conversacion(titulo=titulo_de(texto), evaluacion_id=ciclo if ciclo and db.session.get(
            Evaluacion, ciclo) else None)
        db.session.add(conv)
        db.session.commit()
    db.session.add(MensajeChat(conversacion_id=conv.id, rol="user", texto=texto))
    pendiente = MensajeChat(conversacion_id=conv.id, rol="assistant", estado="pendiente")
    db.session.add(pendiente)
    db.session.commit()
    lanzar_en_segundo_plano(current_app._get_current_object(), responder, pendiente.id)
    return jsonify(_conv_json(conv))


@bp.route("/chat/mensajes/<int:msg_id>/reintentar", methods=["POST"])
@login_requerido
def chat_reintentar(msg_id):
    """Vuelve a responder la misma pregunta cuando la respuesta falló (p. ej. cuota 429 tras cambiar la API key).
    Reutiliza el mensaje con error: la conversación queda limpia, sin repetir la pregunta."""
    from .agentes.chat import responder
    msg = db.get_or_404(MensajeChat, msg_id)
    conv = msg.conversacion
    if msg.rol != "assistant" or msg.estado != "error":
        return jsonify({"error": "Solo se reintentan respuestas con error."}), 400
    if any(m.estado in ("pendiente", "procesando") for m in conv.mensajes):
        return jsonify({"error": "El agente aún está respondiendo."}), 409
    msg.texto, msg.estado, msg.herramientas, msg.fuentes = "", "pendiente", [], []
    db.session.commit()
    lanzar_en_segundo_plano(current_app._get_current_object(), responder, msg.id)
    return jsonify(_conv_json(conv))


@bp.route("/chat/<int:conv_id>/ciclo", methods=["POST"])
@login_requerido
def chat_ciclo(conv_id):
    conv = db.get_or_404(Conversacion, conv_id)
    ciclo = request.form.get("ciclo_id", type=int)
    conv.evaluacion_id = ciclo if ciclo and db.session.get(Evaluacion, ciclo) else None
    db.session.commit()
    return jsonify(_conv_json(conv))


@bp.route("/chat/<int:conv_id>/eliminar", methods=["POST"])
@login_requerido
def chat_eliminar(conv_id):
    conv = db.get_or_404(Conversacion, conv_id)
    db.session.delete(conv)
    db.session.commit()
    return redirect(url_for("web.chat"))


@bp.route("/chat/<int:conv_id>/exportar.json")
@login_requerido
def chat_exportar(conv_id):
    from .agentes.chat import exportar_json
    conv = db.get_or_404(Conversacion, conv_id)
    return Response(exportar_json(conv), mimetype="application/json",
                    headers={"Content-Disposition": f"attachment; filename=chat-capa-{conv.id}.json"})


@bp.route("/api/chat/<int:conv_id>")
@login_requerido
def api_chat(conv_id):
    return jsonify(_conv_json(db.get_or_404(Conversacion, conv_id)))
