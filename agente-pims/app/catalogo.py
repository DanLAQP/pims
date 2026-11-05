"""Catálogo fijo de controles: copia estructurada de
skills/evaluacion-pims/referencias/matriz-controles.md (ISO/IEC 27701:2019 <-> Ley 29733 / D.S. 016-2024-JUS).
Si cambia la matriz del skill, actualizar aquí y ejecutar `flask --app wsgi sembrar-controles`.
"""

DOMINIOS = {
    "G": "Gobierno",
    "L": "Licitud, finalidad e información",
    "D": "Derechos de los titulares (ARCO)",
    "M": "Minimización y ciclo de vida",
    "R": "Terceros y transferencias",
    "S": "Seguridad",
    "E": "Encargado del tratamiento",
}

# (id, bloque, dominio, ambito, nombre, evidencia esperada, ISO/IEC 27701, Ley 29733 / Regl.)
CONTROLES = [
    ("G1", "C", "G", "Org", "Política de protección de datos personales aprobada por la dirección y comunicada", "Política firmada, fecha, difusión", "5.2, 5.3, 6.2.1.1", "Art. 9, 28"),
    ("G2", "C", "G", "Org", "Responsable u oficial de datos personales designado, con funciones definidas", "Designación formal, funciones", "6.3.1.1", "Regl. (oficial de datos personales)"),
    ("G3", "C", "G", "Org", "Registro/inventario de tratamientos actualizado", "Registro con finalidad, datos, plazos, destinatarios", "A.7.2.8", "Art. 29, 34"),
    ("G4", "C", "G", "Org", "Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales", "Constancia de inscripción por banco", "— (requisito local)", "Art. 29, 34"),
    ("G5", "C", "G", "Org", "Capacitación y concienciación del personal en protección de datos", "Plan, registros de asistencia", "6.4.2.2", "Art. 9, 16"),
    ("G6", "C", "G", "Org", "Gestión de incidentes con datos personales y notificación a la Autoridad y titulares", "Procedimiento, registro de incidentes", "6.13.1.1, 6.13.1.5", "Art. 16; Regl. (notificación de incidentes)"),
    ("G7", "C", "G", "Org", "Evaluación de impacto en la privacidad para tratamientos de alto riesgo", "EIPD documentadas", "A.7.2.5", "Regl. (evaluación de impacto)"),
    ("G8", "C", "G", "Org", "Privacidad desde el diseño y por defecto en nuevos proyectos/sistemas", "Checklist en gestión de cambios", "7.4, A.7.4.1–A.7.4.4", "Regl. (privacidad por diseño)"),
    ("L1", "C", "L", "Trat", "Finalidad determinada, explícita y lícita, documentada", "Registro de tratamiento", "A.7.2.1", "Art. 4, 6"),
    ("L2", "C", "L", "Trat", "Base de legitimación identificada (consentimiento o excepción del Art. 14)", "Registro de tratamiento", "A.7.2.2", "Art. 13, 14"),
    ("L3", "C", "L", "Trat", "Consentimiento previo, informado, expreso e inequívoco, registrado; por escrito para datos sensibles", "Formularios, logs, firmas", "A.7.2.3, A.7.2.4", "Art. 5, 13.5, 13.6"),
    ("L4", "C", "L", "Trat", "Información al titular (aviso de privacidad) con el contenido mínimo legal", "Aviso publicado en el punto de recolección", "A.7.3.2, A.7.3.3", "Art. 18"),
    ("D1", "C", "D", "Org", "Procedimiento para atender solicitudes ARCO dentro de plazo", "Procedimiento, canal, registro de solicitudes", "A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9", "Art. 19–22, 24; Regl."),
    ("D2", "C", "D", "Trat", "Mecanismo para revocar el consentimiento y oponerse al tratamiento", "Opción de baja, formulario", "A.7.3.4, A.7.3.5", "Art. 13, 22"),
    ("D3", "C", "D", "Trat", "Control de decisiones basadas únicamente en tratamiento automatizado", "Evaluación, intervención humana", "A.7.3.10", "Art. 23"),
    ("D4", "C", "D", "Org", "Comunicación de rectificaciones/supresiones a terceros destinatarios", "Procedimiento", "A.7.3.7", "Art. 20"),
    ("M1", "C", "M", "Trat", "Recolección limitada a lo adecuado, relevante y no excesivo", "Revisión de formularios/campos", "A.7.4.1, A.7.4.2, A.7.4.4", "Art. 7"),
    ("M2", "C", "M", "Trat", "Datos exactos y actualizados", "Procedimiento de actualización", "A.7.4.3", "Art. 8"),
    ("M3", "C", "M", "Trat", "Plazos de conservación definidos y eliminación/anonimización segura", "Política de retención, actas de eliminación", "A.7.4.5, A.7.4.7, A.7.4.8", "Art. 8"),
    ("M4", "C", "M", "Trat", "Control de archivos temporales y copias", "Procedimiento de borrado", "A.7.4.6", "Art. 9, 16"),
    ("R1", "C", "R", "Trat", "Contrato con cada encargado con cláusulas de protección de datos", "Contratos/adendas", "A.7.2.6, 6.12.1.2", "Art. 30"),
    ("R2", "C", "R", "Trat", "Flujo transfronterizo con nivel adecuado o garantías/consentimiento", "Análisis del país destino, cláusulas", "A.7.5.1, A.7.5.2", "Art. 11, 15"),
    ("R3", "C", "R", "Org", "Registro de transferencias y comunicaciones a terceros", "Registro", "A.7.5.3, A.7.5.4", "Art. 18; Regl."),
    ("R4", "C", "R", "Trat", "Corresponsables identificados con acuerdo de responsabilidades", "Acuerdo", "A.7.2.7", "Art. 28"),
    ("S1", "C", "S", "Trat", "Control de acceso por perfiles y mínimo privilegio", "Matriz de accesos, revisiones", "6.6.1.2, 6.6.2.1, 6.6.2.2", "Art. 9, 16"),
    ("S2", "C", "S", "Trat", "Cifrado en almacenamiento y transmisión según sensibilidad", "Configuraciones, políticas", "6.7.1.1, A.7.4.9", "Art. 16"),
    ("S3", "C", "S", "Org", "Compromisos de confidencialidad del personal y terceros", "Cláusulas/NDA", "6.4.1.2, 6.10.2.4", "Art. 17"),
    ("S4", "C", "S", "Trat", "Copias de respaldo, registros de acceso (logs) y medidas físicas", "Política de respaldo, logs", "6.8, 6.9.3.1, 6.9.4.1", "Art. 16"),
    ("E1", "E", "E", "Org", "Contrato con el cliente que define objeto, finalidad e instrucciones", "Contratos", "B.8.2.1, B.8.2.2", "Art. 30"),
    ("E2", "E", "E", "Org", "Tratamiento solo según instrucciones; sin uso propio ni marketing", "Políticas internas, controles", "B.8.2.2, B.8.2.3", "Art. 30"),
    ("E3", "E", "E", "Org", "Aviso al cliente si una instrucción infringe la normativa", "Procedimiento", "B.8.2.4", "Art. 30"),
    ("E4", "E", "E", "Org", "Apoyo al cliente en ARCO, EIPD e incidentes", "Procedimientos de asistencia", "B.8.2.5, B.8.3.1", "Art. 30"),
    ("E5", "E", "E", "Org", "Registros del tratamiento realizado por encargo", "Registro", "B.8.2.6", "Art. 30"),
    ("E6", "E", "E", "Org", "Devolución o eliminación de los datos al finalizar el servicio", "Actas de devolución/eliminación", "B.8.4.2", "Art. 30"),
    ("E7", "E", "E", "Org", "Control de subencargados (autorización previa, aviso de cambios)", "Lista de subencargados, autorizaciones", "B.8.5.6–B.8.5.8", "Art. 30"),
    ("E8", "E", "E", "Org", "Transferencias y divulgaciones solo autorizadas; aviso de requerimientos de autoridades", "Registro, procedimiento", "B.8.5.1–B.8.5.5", "Art. 15, 30"),
]

# Controles del bloque C que también aplican al encargado
COMUNES_ENCARGADO = {"S1", "S2", "S3", "S4", "G5", "G6"}
