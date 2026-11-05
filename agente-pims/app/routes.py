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
from .models import (Control, Evaluacion, Evidencia, Organizacion, PlanAccion, ResultadoControl, SeguimientoPlan,
                     Tratamiento)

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
    orgs = Organizacion.query.order_by(Organizacion.id.desc()).all()
    return render_template("inicio.html", orgs=orgs)


@bp.route("/organizaciones/nueva", methods=["GET", "POST"])
@login_requerido
def org_nueva():
    if request.method == "POST":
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
    """Caso ficticio NovaSalud con las 25 brechas del informe de Priva ya importadas."""
    from .cli import crear_demo_novasalud, importar_informe_demo
    org = crear_demo_novasalud()
    ev = importar_informe_demo(org)
    flash("Caso demo NovaSalud (ficticio) creado con las brechas del informe de Priva.", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


@bp.route("/organizaciones/<int:org_id>")
@login_requerido
def org_detalle(org_id):
    org = db.get_or_404(Organizacion, org_id)
    return render_template("org_detalle.html", org=org, n_casillas=len(calculos.casillas_esperadas(org)))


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
    n = importador.importar_brechas(ev, texto)
    flash(f"Se importaron {n} brechas. Revise su estado y pulse «Generar planes con Remedia».", "ok")
    return redirect(url_for("web.ciclo", ev_id=ev.id))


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
    ev = _nuevo_ciclo(org, "evaluador", "Agente evaluador (skill evaluacion-pims)")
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
                           cronograma=informe.cronograma(ev))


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
    return send_from_directory(current_app.static_folder, "arquitectura.html")


@bp.route("/controles")
@login_requerido
def controles():
    return render_template("controles.html", controles=Control.query.order_by(Control.bloque, Control.id).all())
