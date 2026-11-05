import click

from .catalogo import CONTROLES
from .extensions import db
from .models import Control, Evaluacion, Evidencia, Organizacion, Tratamiento


def sembrar_controles(actualizar=False):
    for cid, bloque, dom, ambito, nombre, evid, iso, ley in CONTROLES:
        c = db.session.get(Control, cid)
        if c is None:
            db.session.add(Control(id=cid, bloque=bloque, dominio=dom, ambito=ambito, nombre=nombre,
                                   evidencia_esperada=evid, iso=iso, ley=ley))
        elif actualizar:
            c.bloque, c.dominio, c.ambito, c.nombre = bloque, dom, ambito, nombre
            c.evidencia_esperada, c.iso, c.ley = evid, iso, ley
    db.session.commit()


def sembrar_controles_si_falta():
    if Control.query.count() < len(CONTROLES):
        sembrar_controles()


def marcar_ejecuciones_huerfanas():
    """Si el contenedor se reinició a mitad de un flujo, la evaluación queda marcada como error."""
    from .models import SeguimientoPlan
    for ev in Evaluacion.query.filter(Evaluacion.estado.in_(["evaluando", "validando", "remediando"])):
        ev.estado, ev.error = "error", "Ejecución interrumpida por reinicio del servicio."
    for s in SeguimientoPlan.query.filter(SeguimientoPlan.procesamiento.in_(["pendiente", "procesando"])):
        s.procesamiento, s.dictamen = "error", "Verificación interrumpida por reinicio del servicio."
    db.session.commit()


def crear_demo_novasalud() -> Organizacion:
    """Caso ficticio de fase3-asistente/caso-novasalud.md."""
    org = Organizacion(
        nombre="NovaSalud Clínicas S.A.C. (ficticia)", sector="Salud privada",
        tamano="3 sedes, 180 trabajadores, ~25 000 pacientes activos", rol="responsable",
        alcance="Toda la organización",
        descripcion=("Clínica con consulta externa, laboratorio y odontología en Lima. No hay oficial de datos "
                     "personales; el jefe de TI 've el tema'. Capacitación limitada a una charla de inducción. "
                     "No se han realizado evaluaciones de impacto. Solicitudes ARCO llegan al correo de recepción "
                     "sin procedimiento (2025: 12 recibidas, 4 sin respuesta). Laptops sin cifrar; en marzo de 2026 "
                     "robaron una laptop con exportaciones Excel de pacientes y no se notificó a la Autoridad ni a "
                     "los pacientes. Política de privacidad web: plantilla genérica de 2019 sin destinatarios, "
                     "transferencias ni plazos de conservación."))
    T = [
        dict(nombre="Historias clínicas (MediCloud)", finalidad="Atención médica de pacientes",
             titulares="Pacientes", categorias_datos="Identificación, datos de salud", datos_sensibles=True,
             base_legal="Prestación de servicios de salud", encargados="MediCloud (SaaS, proveedor peruano)",
             transferencia_internacional=True, conservacion="No definido", sistema="MediCloud (datos en EE. UU.)",
             inscrito_rnpdp="si"),
        dict(nombre="Citas web", finalidad="Agendar citas y enviar promociones", titulares="Pacientes y prospectos",
             categorias_datos="Nombre, DNI, fecha de nacimiento, estado civil, ocupación, ingresos mensuales, "
                              "correo, celular", datos_sensibles=True, base_legal="Consentimiento (casilla premarcada)",
             encargados="", transferencia_internacional=False, conservacion="No definido",
             sistema="Formulario web", inscrito_rnpdp="desconocido"),
        dict(nombre="Marketing (WhatsApp y correo)", finalidad="Promociones comerciales",
             titulares="Toda la base de pacientes", categorias_datos="Nombre, celular, correo", datos_sensibles=False,
             base_legal="Casilla premarcada del formulario", encargados="", transferencia_internacional=False,
             conservacion="No definido", sistema="WhatsApp, correo", inscrito_rnpdp="desconocido"),
        dict(nombre="Planilla", finalidad="Gestión de remuneraciones", titulares="Trabajadores",
             categorias_datos="Cuentas bancarias, sueldos, descansos médicos", datos_sensibles=True,
             base_legal="Relación laboral", encargados="Proveedor local de nómina (solo cláusula de confidencialidad)",
             transferencia_internacional=False, conservacion="No definido", sistema="Proveedor de nómina",
             inscrito_rnpdp="no"),
        dict(nombre="Selección de personal", finalidad="Reclutamiento", titulares="Postulantes",
             categorias_datos="CV", datos_sensibles=False, base_legal="No definida", encargados="Google (Drive)",
             transferencia_internacional=True, conservacion="Sin plazo (CV desde 2018)",
             sistema="Correo y Google Drive compartido", inscrito_rnpdp="desconocido"),
        dict(nombre="Videovigilancia", finalidad="Seguridad de las sedes", titulares="Pacientes, visitantes y personal",
             categorias_datos="Imágenes", datos_sensibles=False, base_legal="Interés de seguridad",
             encargados="", transferencia_internacional=False, conservacion="60 días",
             sistema="40 cámaras (incluye vestidor del laboratorio); carteles solo en la entrada principal",
             inscrito_rnpdp="desconocido"),
    ]
    for t in T:
        org.tratamientos.append(Tratamiento(**t))
    org.evidencias += [
        Evidencia(titulo="Contrato de licencia MediCloud", tipo="declaración",
                  contenido="Contrato comercial sin cláusulas de protección de datos. 25 personas de admisión con "
                            "lectura de la HC completa. Cifrado en reposo por el proveedor. Respaldos diarios."),
        Evidencia(titulo="Formulario de citas", tipo="declaración",
                  contenido="Casilla premarcada: 'Acepto la política de privacidad y recibir promociones'."),
        Evidencia(titulo="Marketing", tipo="declaración",
                  contenido="Sin opción de baja en WhatsApp; enlace 'desuscribirse' en el correo."),
        Evidencia(titulo="Constancia de inscripción banco 'Pacientes'", tipo="declaración",
                  contenido="Banco 'Pacientes' inscrito; banco 'Trabajadores' no inscrito."),
    ]
    db.session.add(org)
    db.session.commit()
    return org


def importar_informe_demo(org) -> Evaluacion:
    """Ciclo de remediación con las brechas de la sección 5 del informe P1 de Priva (caso NovaSalud)."""
    from datetime import date
    from pathlib import Path

    from .importador import importar_brechas
    ruta = Path(__file__).parent / "datos" / "informe-novasalud.md"
    ev = Evaluacion(organizacion_id=org.id, origen="importado", fecha_inicio=date.today(),
                    informe_origen="Informe de evaluación de Priva – NovaSalud (P1-informe.md)", indice_global=12.1)
    db.session.add(ev)
    db.session.commit()
    importar_brechas(ev, ruta.read_text(encoding="utf-8"))
    return ev


def registrar(app):
    @app.cli.command("sembrar-controles")
    def _sembrar():
        """Carga/actualiza el catálogo de controles desde catalogo.py."""
        sembrar_controles(actualizar=True)
        click.echo(f"{Control.query.count()} controles en el catálogo.")

    @app.cli.command("demo")
    def _demo():
        """Crea la organización ficticia NovaSalud para probar el agente."""
        org = crear_demo_novasalud()
        click.echo(f"Organización demo creada: #{org.id} {org.nombre}")

    @app.cli.command("evaluar")
    @click.argument("organizacion_id", type=int)
    def _evaluar(organizacion_id):
        """Ejecuta el flujo agéntico completo en primer plano (sin la interfaz web)."""
        from .agentes.orquestador import ejecutar_flujo
        ev = Evaluacion(organizacion_id=organizacion_id, origen="evaluador")
        db.session.add(ev)
        db.session.commit()
        click.echo(f"Evaluación #{ev.id} iniciada…")
        ejecutar_flujo(ev.id)
        ev = db.session.get(Evaluacion, ev.id)
        click.echo(f"Estado: {ev.estado} · Índice: {ev.indice_global} % · Planes: {len(ev.planes)} · {ev.error or ''}")
