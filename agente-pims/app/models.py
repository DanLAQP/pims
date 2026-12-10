"""Modelo de datos del agente PIMS.

Cada tabla responde a un requisito de información documentada:
- Organizacion / Tratamiento  -> contexto y registro de tratamientos (ISO 27701 5.2, A.7.2.8; Ley 29733 Art. 29, 34)
- Evidencia                   -> base de la clasificación (regla: ningún "Cumple" sin evidencia)
- Control                     -> matriz unificada ISO/IEC 27701 <-> Ley 29733 (catálogo fijo)
- Evaluacion (ciclo de remediación) / ResultadoControl (brecha) -> no conformidades de entrada (27001 cl. 9.2, 10.2)
- PlanAccion / Accion         -> acción correctiva: contención, causa raíz, acciones (27001 cl. 10.2 a–c)
- SeguimientoPlan             -> evidencia de cierre y verificación de eficacia (27001 cl. 10.2 d–g)
- TrazaAgente                 -> registro auditable de lo que hizo cada agente (27001 cl. 7.5; 27701 6.9.4.1)
"""
from datetime import datetime, timezone

from .extensions import db


def ahora():
    return datetime.now(timezone.utc)


class Organizacion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    sector = db.Column(db.String(120), nullable=False)
    tamano = db.Column(db.String(200))
    rol = db.Column(db.String(20), nullable=False, default="responsable")  # responsable | encargado | ambos
    alcance = db.Column(db.String(300), default="Toda la organización")
    descripcion = db.Column(db.Text, default="")  # prácticas declaradas
    creado = db.Column(db.DateTime(timezone=True), default=ahora)

    tratamientos = db.relationship("Tratamiento", backref="organizacion", cascade="all, delete-orphan")
    evidencias = db.relationship("Evidencia", backref="organizacion", cascade="all, delete-orphan")
    evaluaciones = db.relationship(
        "Evaluacion", backref="organizacion", cascade="all, delete-orphan",
        order_by="Evaluacion.id.desc()",
    )

    def to_dict(self):
        return {
            "id": self.id, "nombre": self.nombre, "sector": self.sector, "tamano": self.tamano,
            "rol": self.rol, "alcance": self.alcance, "descripcion": self.descripcion,
        }


class Tratamiento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    organizacion_id = db.Column(db.Integer, db.ForeignKey("organizacion.id"), nullable=False)
    nombre = db.Column(db.String(200), nullable=False)
    finalidad = db.Column(db.Text, default="")
    titulares = db.Column(db.String(300), default="")
    categorias_datos = db.Column(db.Text, default="")
    datos_sensibles = db.Column(db.Boolean, default=False)
    base_legal = db.Column(db.String(300), default="")
    encargados = db.Column(db.String(300), default="")
    transferencia_internacional = db.Column(db.Boolean, default=False)
    conservacion = db.Column(db.String(200), default="")
    sistema = db.Column(db.String(200), default="")
    inscrito_rnpdp = db.Column(db.String(20), default="desconocido")  # si | no | desconocido

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Evidencia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    organizacion_id = db.Column(db.Integer, db.ForeignKey("organizacion.id"), nullable=False)
    titulo = db.Column(db.String(200), nullable=False)
    tipo = db.Column(db.String(60), default="declaración")  # documento | registro | captura | declaración
    contenido = db.Column(db.Text, default="")
    creado = db.Column(db.DateTime(timezone=True), default=ahora)

    def to_dict(self):
        return {"id": self.id, "titulo": self.titulo, "tipo": self.tipo, "contenido": self.contenido}


class Control(db.Model):
    id = db.Column(db.String(4), primary_key=True)  # G1, L3, E7...
    bloque = db.Column(db.String(1), nullable=False)  # C (responsable) | E (encargado)
    dominio = db.Column(db.String(1), nullable=False)  # G L D M R S E
    nombre = db.Column(db.Text, nullable=False)
    ambito = db.Column(db.String(4), nullable=False)  # Org | Trat
    evidencia_esperada = db.Column(db.String(300))
    iso = db.Column(db.String(120))
    ley = db.Column(db.String(160))

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Evaluacion(db.Model):
    """Ciclo de remediación: un conjunto de brechas (importadas de un informe o generadas por el evaluador)
    y los planes de acción correctiva que las tratan."""
    id = db.Column(db.Integer, primary_key=True)
    organizacion_id = db.Column(db.Integer, db.ForeignKey("organizacion.id"), nullable=False)
    origen = db.Column(db.String(12), default="importado")  # importado | evaluador
    informe_origen = db.Column(db.String(300), default="")
    fecha_inicio = db.Column(db.Date)
    # pendiente | evaluando | validando | remediando | completada | error
    estado = db.Column(db.String(20), default="pendiente")
    fase_detalle = db.Column(db.String(300), default="")
    creado = db.Column(db.DateTime(timezone=True), default=ahora)
    finalizado = db.Column(db.DateTime(timezone=True))
    indice_global = db.Column(db.Float)
    indice_dominios = db.Column(db.JSON, default=dict)
    confianza = db.Column(db.String(10))
    resumen = db.Column(db.Text, default="")
    limitaciones = db.Column(db.Text, default="")
    resumen_plan = db.Column(db.Text, default="")
    validacion = db.Column(db.JSON, default=dict)
    error = db.Column(db.Text)
    tokens_entrada = db.Column(db.Integer, default=0)
    tokens_salida = db.Column(db.Integer, default=0)
    # Procedimiento interno que el agente debe cumplir además del skill ("" = genérico; "GB6-PRC-NC-01" = UNSA)
    procedimiento = db.Column(db.String(30), default="")
    prefijo_capa = db.Column(db.String(16), default="")  # p. ej. CAPA-26-004-R -> CAPA-26-004-R01

    resultados = db.relationship("ResultadoControl", backref="evaluacion", cascade="all, delete-orphan")
    planes = db.relationship(
        "PlanAccion", backref="evaluacion", cascade="all, delete-orphan", order_by="PlanAccion.codigo",
    )
    traza = db.relationship(
        "TrazaAgente", backref="evaluacion", cascade="all, delete-orphan", order_by="TrazaAgente.id",
    )


class ResultadoControl(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    evaluacion_id = db.Column(db.Integer, db.ForeignKey("evaluacion.id"), nullable=False)
    control_id = db.Column(db.String(4), db.ForeignKey("control.id"))  # control principal
    codigo_origen = db.Column(db.String(12))  # B1, B2... del informe importado
    controles_txt = db.Column(db.String(120), default="")  # "L1, M1"
    tratamiento_txt = db.Column(db.String(200), default="")
    tratamiento_id = db.Column(db.Integer, db.ForeignKey("tratamiento.id"))  # None = control organizacional
    estado = db.Column(db.String(3), nullable=False)  # C P NC NA SE
    evidencia = db.Column(db.Text, default="")
    hallazgo = db.Column(db.Text, default="")
    justificacion = db.Column(db.Text, default="")
    impacto = db.Column(db.Integer)
    probabilidad = db.Column(db.Integer)
    riesgo = db.Column(db.String(5))  # Alto | Medio | Bajo (calculado por código)
    agravante = db.Column(db.String(200), default="")
    recomendacion = db.Column(db.Text, default="")
    responsable = db.Column(db.String(120), default="")
    horizonte = db.Column(db.String(20), default="")

    control = db.relationship("Control")
    tratamiento = db.relationship("Tratamiento")

    @property
    def codigo(self):
        return self.codigo_origen or f"B{self.id}"

    @property
    def controles(self) -> str:
        return self.controles_txt or self.control_id or ""

    @property
    def ambito_txt(self) -> str:
        if self.tratamiento:
            return self.tratamiento.nombre
        return self.tratamiento_txt or "Organización"

    def _refs(self, campo):
        ids = [c.strip() for c in self.controles.replace(";", ",").split(",") if c.strip()]
        vals = []
        for cid in ids:
            c = db.session.get(Control, cid)
            v = getattr(c, campo) if c else None
            if v and v not in vals:
                vals.append(v)
        return "; ".join(vals)

    @property
    def ref_iso(self):
        return self._refs("iso")

    @property
    def ref_ley(self):
        return self._refs("ley")

    def to_dict(self):
        d = {c.name: getattr(self, c.name) for c in self.__table__.columns}
        d.update(codigo=self.codigo, controles=self.controles, tratamiento=self.ambito_txt,
                 control_nombre=self.control.nombre if self.control else "", iso=self.ref_iso, ley=self.ref_ley)
        return d


plan_brecha = db.Table(
    "plan_brecha",
    db.Column("plan_id", db.Integer, db.ForeignKey("plan_accion.id"), primary_key=True),
    db.Column("resultado_id", db.Integer, db.ForeignKey("resultado_control.id"), primary_key=True),
)


class PlanAccion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    evaluacion_id = db.Column(db.Integer, db.ForeignKey("evaluacion.id"), nullable=False)
    codigo = db.Column(db.String(20), nullable=False)  # AC-01 | CAPA-26-004-R01
    tipo = db.Column(db.String(15), default="correctiva")  # correctiva | verificacion
    titulo = db.Column(db.String(300), nullable=False)
    riesgo = db.Column(db.String(5))
    causa_categoria = db.Column(db.String(20))
    causa = db.Column(db.Text, default="")
    porques = db.Column(db.JSON, default=list)
    contencion = db.Column(db.Text, default="")
    contencion_dias = db.Column(db.Integer)
    indicador = db.Column(db.Text, default="")
    meta = db.Column(db.String(200), default="")
    metodo = db.Column(db.Text, default="")
    verificacion_dias = db.Column(db.Integer)
    dependencias = db.Column(db.String(200), default="")
    estado = db.Column(db.String(12), default="Abierta")  # Abierta En curso Cerrada Eficaz No eficaz
    version = db.Column(db.Integer, default=1)  # sube cada vez que se reabre por "No eficaz"
    contencion_ejecutada = db.Column(db.Date)
    fecha_cierre = db.Column(db.Date)
    fecha_eficacia = db.Column(db.Date)
    medicion = db.Column(db.Text, default="")
    dictamen = db.Column(db.Text, default="")
    historial = db.Column(db.JSON, default=list)  # versiones anteriores del análisis
    # GB6-PRC-NC-01 (UNSA): paso 3, paso 7 y paso 8
    nc_similares = db.Column(db.Text, default="")  # revisión de NC similares y reincidencias
    reincidencia_de = db.Column(db.String(60), default="")  # CAPA/NC anterior que reincide
    cambios_sgpi = db.Column(db.Text, default="")  # documentos del SGPI que se actualizan
    escalado = db.Column(db.Date)  # fecha de escalamiento a Rectorado
    escalamiento = db.Column(db.Text, default="")  # motivo registrado

    seguimientos = db.relationship("SeguimientoPlan", backref="plan", cascade="all, delete-orphan",
                                   order_by="SeguimientoPlan.id")

    brechas = db.relationship("ResultadoControl", secondary=plan_brecha, backref="planes")
    acciones = db.relationship("Accion", backref="plan", cascade="all, delete-orphan", order_by="Accion.id")


class Accion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey("plan_accion.id"), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    responsable = db.Column(db.String(120), nullable=False)
    plazo_dias = db.Column(db.Integer, nullable=False)
    presupuesto = db.Column(db.Integer)  # soles (GB6-PRC-NC-01 paso 4); 0 = recursos internos
    evidencia_cierre = db.Column(db.Text, default="")  # evidencia esperada
    evidencia_presentada = db.Column(db.Text, default="")
    fecha_cierre = db.Column(db.Date)
    estado = db.Column(db.String(12), default="Abierta")  # Abierta | Cerrada


class SeguimientoPlan(db.Model):
    """Avance que registra el responsable; el agente verificador lo dictamina (cl. 10.2 d–e)."""
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey("plan_accion.id"), nullable=False)
    ts = db.Column(db.DateTime(timezone=True), default=ahora)
    fecha = db.Column(db.Date)
    contencion_ejecutada = db.Column(db.Boolean, default=False)
    evidencias = db.Column(db.JSON, default=dict)  # {accion_id: evidencia presentada}
    medicion = db.Column(db.Text, default="")  # valor medido del indicador de eficacia
    comentario = db.Column(db.Text, default="")
    procesamiento = db.Column(db.String(12), default="pendiente")  # pendiente | procesando | listo | error
    estado_anterior = db.Column(db.String(12))
    estado_resultante = db.Column(db.String(12))
    dictamen = db.Column(db.Text, default="")


class TrazaAgente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    evaluacion_id = db.Column(db.Integer, db.ForeignKey("evaluacion.id"), nullable=False)
    ts = db.Column(db.DateTime(timezone=True), default=ahora)
    agente = db.Column(db.String(30))  # orquestador | evaluador | remediador | validador
    tipo = db.Column(db.String(20))  # inicio | modelo | herramienta | validacion | fin | error
    nombre = db.Column(db.String(80), default="")
    entrada = db.Column(db.Text, default="")
    salida = db.Column(db.Text, default="")


class Conversacion(db.Model):
    """Chat de consulta con el agente sobre acciones correctivas (base docs_para_modelo + ciclo opcional)."""
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), default="Nueva consulta")
    evaluacion_id = db.Column(db.Integer, db.ForeignKey("evaluacion.id", ondelete="SET NULL"))  # ciclo de contexto
    creado = db.Column(db.DateTime(timezone=True), default=ahora)
    tokens_entrada = db.Column(db.Integer, default=0)
    tokens_salida = db.Column(db.Integer, default=0)

    evaluacion = db.relationship("Evaluacion")
    mensajes = db.relationship("MensajeChat", backref="conversacion", cascade="all, delete-orphan",
                               order_by="MensajeChat.id")


class MensajeChat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    conversacion_id = db.Column(db.Integer, db.ForeignKey("conversacion.id"), nullable=False)
    ts = db.Column(db.DateTime(timezone=True), default=ahora)
    rol = db.Column(db.String(10), nullable=False)  # user | assistant
    texto = db.Column(db.Text, default="")
    estado = db.Column(db.String(12), default="listo")  # pendiente | procesando | listo | error
    herramientas = db.Column(db.JSON, default=list)  # [{nombre, entrada, resumen}] -> traza auditable
    fuentes = db.Column(db.JSON, default=list)  # documentos consultados

    def to_dict(self):
        return {"id": self.id, "rol": self.rol, "texto": self.texto, "estado": self.estado,
                "herramientas": self.herramientas or [], "fuentes": self.fuentes or [],
                "ts": self.ts.isoformat() if self.ts else None}
