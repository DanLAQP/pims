"""Datos sintéticos del caso UNSA para el Grupo B6 (Acciones Correctivas).

Fuente: GB6-REG-CAPA-01 v8.0, GB3-INF-AUD-01 v10.0 (AUD-2026-004) y el exporte de auditorías del sistema PIMS
(generado por grupob6). Todas las personas, correos, montos y fechas son ficticios (información sintética).
"""

ORGANIZACION = "Universidad Nacional de San Agustín de Arequipa (UNSA)"
AUDITORIA = "AUD-2026-004"
FECHA_CORTE = "2026-11-30"
OSI = "Ing. Carlos M. Benítez — Oficial de Seguridad de la Información (OSI / DPO)"
LEAD_GB6 = "Ing. Aldo Gutiérrez Ramos — Lead Macro Grupo B GB6 (Acciones Correctivas)"
AUDITOR_LIDER = "C.P.C. Jorge Apaza Huamán — Auditor Interno Líder"

PERSONAS = {
    "salinas": ("Ing. Paola Andrea Salinas Vega", "Oficina de Tecnologías de Información", "psalinasv@unsa.edu.pe"),
    "paredes": ("Ing. Miguel Ángel Paredes Núñez", "Órgano de Control Institucional", "mparedesn@unsa.edu.pe"),
    "chavez": ("CPC. Víctor Hugo Chávez Aguilar", "Oficina de Tesorería", "vchaveza@unsa.edu.pe"),
    "quispe": ("María Fernanda Quispe Huamán", "Oficina de Protección de Datos Personales", "mfquispeh@unsa.edu.pe"),
    "diaz": ("CPC. Rosa Elena Díaz Cáceres", "Órgano de Control Institucional", "rdiazcac@unsa.edu.pe"),
    "zarate": ("Ing. Carlos Alberto Zárate Prado", "Oficina de Tecnologías de Información", "czaratep@unsa.edu.pe"),
    "huarca": ("Ing. Fredy Omar Huarca Condori", "Filial Majes (El Pedregal)", "fhuarcac@unsa.edu.pe"),
    "flores": ("Mg. Carmen Luz Flores Mamani", "Oficina de Registro Académico", "cfloresm@unsa.edu.pe"),
    "torres": ("Mg. Nidia Luz Torres Begazo", "Filial Camaná", "ntorresb@unsa.edu.pe"),
    "luque": ("Ing. Luis Guillermo Luque Condori", "Oficina de Tecnologías de Información", "lluquecon@unsa.edu.pe"),
}

# Hallazgos de la auditoría interna AUD-2026-004 (M = NC mayor, N = NC menor, O = observación)
# id, clasificación, cláusula ISO/IEC 27701:2025, hallazgo, evidencia objetiva, controles de la matriz Remedia, riesgo
HALLAZGOS = [
    ("H-01", "N", "6.4", "El riesgo RSK-2026-CAM-03 (padrón de postulantes de la Filial Camaná) sigue sin tratamiento "
     "enlazado; el incidente INC-013 (GB4-REG-INC-01) repite el escenario.", "GB4-REG-INC-01 / INC-013", "G7, S4", "Alto"),
    ("H-02", "M", "7.4", "Persisten las cuentas genéricas TES-GEN-01/02 de Tesorería pese al compromiso CAPA-2022-002-04 "
     "(reincidencia desde 2022).", "Usuarios TES-GEN-01/02 activos en el directorio", "S1, R3", "Alto"),
    ("H-03", "O", "8.2", "El portal ARCO-P web atiende solo 4 de 5 derechos: la portabilidad es parcial.",
     "Portal ARCO-P v2.3, backlog P-118", "D1", "Medio"),
    ("H-04", "N", "9.1", "Los indicadores de las filiales no alimentan el tablero GB8-KPI-TAB-01 desde julio de 2026 y un "
     "rol docente puede aprobar sus propias actas en el módulo de notas.", "Tablero GB8 julio–octubre 2026", "S1, G1", "Alto"),
    ("H-05", "O", "10.1", "La mejora continua CI-2024-11 (MDM con BitLocker en 120 laptops de filiales) no registra avance "
     "desde junio de 2026.", "Expediente CI-2024-11", "S2", "Medio"),
    ("H-06", "N", "5.5", "Doce docentes externos de posgrado mantienen acceso VPN sin MFA a noviembre de 2026.",
     "Directorio VPN-EXT-2026-11", "S1, G5", "Alto"),
    ("H-07", "O", "6.9", "El cifrado de la base de datos legacy de Tesorería cubre los índices pero no los blobs de "
     "vouchers escaneados.", "TESORERIA-DBF, blobs de 1,1 GB", "S2", "Medio"),
    ("H-08", "M", "10.2", "Veinte CAPAs de la transición 2025–2026 vencieron sin cierre y requieren escalamiento a "
     "Rectorado; los cierres 2024–2025 no midieron eficacia.", "Tablero ROJO nov-2026 (20 CAPAs)", "G1, G2", "Alto"),
]

CLASIFICACION = {"M": "No conformidad mayor", "N": "No conformidad menor", "O": "Observación"}

# CAPA-ID, hallazgo, causa raíz registrada, acción correctiva, persona, presupuesto S/, plazo, RAG, estado, avance %,
# vínculo (incidente o histórico)
CAPAS = [
    ("CAPA-26-004-01", "H-01", "Riesgo registrado sin plan de tratamiento",
     "Enlazar el tratamiento al riesgo RSK-2026-CAM-03 (padrón Camaná) con un control del informe", "salinas", 5400,
     "2026-11-20", "ROJO", "ABIERTA", 35, "GB4-INC-013"),
    ("CAPA-26-004-02", "H-01", "Proceso de selección del proveedor demorado",
     "Renovar el convenio del SOC con monitoreo 24/7 para las 3 sedes (vence 2026-12-31)", "salinas", 96000,
     "2026-11-25", "ROJO", "ABIERTA", 10, "GB6/HIST-2025-01"),
    ("CAPA-26-004-03", "H-01", "Programa anual de auditoría sin enfoque multisede",
     "Actualizar el programa de auditoría 2027 con enfoque multisede y de transición 2025", "paredes", 4300,
     "2026-12-15", "ÁMBAR", "EN CURSO", 76, "GB6/HIST-2025-03"),
    ("CAPA-26-004-04", "H-02", "Los cajeros comparten credenciales por turnos",
     "Eliminar definitivamente las cuentas genéricas TES-GEN-01/02 reincidentes desde 2022", "chavez", 7200,
     "2026-10-10", "ROJO", "ABIERTA", 20, "GB6/HIST-2022-03"),
    ("CAPA-26-004-05", "H-02", "Registro manual de cesiones en hojas de cálculo",
     "Implementar el registro automatizado de cesiones exigido por el D.S. 016-2024-JUS", "quispe", 16700,
     "2026-10-20", "ROJO", "ABIERTA", 50, "GB6/HIST-2025-02"),
    ("CAPA-26-004-06", "H-02", "Conocimiento disperso en actas",
     "Documentar las lecciones aprendidas del ciclo de transición para la recertificación", "diaz", 3600,
     "2027-02-20", "ÁMBAR", "EN CURSO", 52, "GB6/HIST-2025-03"),
    ("CAPA-26-004-07", "H-03", "Backlog P-118 sin desarrollador asignado",
     "Concluir el módulo de portabilidad del portal ARCO-P web", "zarate", 24500, "2026-11-30", "ROJO", "ABIERTA",
     55, "GB6/HIST-2025-01"),
    ("CAPA-26-004-08", "H-03", "Alta rotación del personal CAS en la filial",
     "Capacitar al personal CAS nuevo de Majes (52 personas) antes del cierre del semestre 2026-II", "huarca", 13500,
     "2026-11-12", "ROJO", "ABIERTA", 35, "GB6/HIST-2025-02"),
    ("CAPA-26-004-09", "H-04", "Job ETL de filiales caído desde julio sin alerta",
     "Reactivar la alimentación de indicadores de filiales al tablero GB8-KPI-TAB-01", "zarate", 8900, "2026-09-25",
     "ROJO", "ABIERTA", 15, "GB6/HIST-2025-03"),
    ("CAPA-26-004-10", "H-04", "Rol docente con permiso de aprobación de actas",
     "Corregir la segregación de funciones en el módulo de notas (docente que aprueba sus actas)", "flores", 10800,
     "2026-09-18", "ROJO", "ABIERTA", 28, "GB6/HIST-2025-01"),
    ("CAPA-26-004-11", "H-05", "Licencias MDM vencidas sin renovación",
     "Retomar la mejora continua CI-2024-11 (MDM con BitLocker en filiales)", "torres", 31200, "2026-11-10", "ROJO",
     "ABIERTA", 40, "GB6/HIST-2025-02"),
    ("CAPA-26-004-12", "H-05", "Reporte multisede sin formato único",
     "Publicar el informe de seguimiento multisede con semáforo por sede y control", "paredes", 5200, "2026-12-28",
     "ÁMBAR", "EN CURSO", 69, "GB6/HIST-2025-03"),
    ("CAPA-26-004-13", "H-06", "Docentes en el extranjero sin token MFA",
     "Enrolar en MFA a los 12 docentes externos de posgrado con acceso VPN vigente", "luque", 6400, "2026-10-25",
     "ROJO", "ABIERTA", 30, "GB6/HIST-2025-01"),
    ("CAPA-26-004-14", "H-06", "Auditores internos formados solo en la versión 2019",
     "Ejecutar el taller de transición ISO/IEC 27701:2025 para 30 auditores internos", "paredes", 14600,
     "2027-01-25", "ÁMBAR", "EN CURSO", 63, "GB6/HIST-2025-02"),
    ("CAPA-26-004-15", "H-07", "La fase 2024 de cifrado cubrió solo los índices",
     "Cifrar los blobs de vouchers escaneados de Tesorería pendientes de la fase 2024", "chavez", 23400,
     "2026-11-05", "ROJO", "ABIERTA", 45, "GB6/HIST-2025-03"),
    ("CAPA-26-004-16", "H-07", "Evidencias de filiales en correos personales",
     "Integrar las evidencias de filiales al repositorio documental con firma del enlace", "huarca", 7800,
     "2027-02-08", "ÁMBAR", "EN CURSO", 54, "GB6/HIST-2025-01"),
    ("CAPA-26-004-17", "H-08", "Sin plan consolidado de cierre de CAPAs",
     "Presentar el plan de cierre de las 20 CAPAs vencidas con hitos semanales hasta febrero de 2027", "diaz", 4800,
     "2026-12-05", "ROJO", "ABIERTA", 25, "GB6/HIST-2025-02"),
    ("CAPA-26-004-18", "H-08", "Cierres sin medición de eficacia",
     "Medir la eficacia de las CAPAs cerradas 2024–2025 con muestreo de reincidencia", "diaz", 6900, "2027-01-30",
     "ÁMBAR", "EN CURSO", 47, "GB6/HIST-2025-03"),
]

# Análisis de 5 porqués por hallazgo (lo valida el OSI / DPO antes del cierre). Categoría según criterios-acciones.
PORQUES = {
    "H-01": ("Gobierno", [
        "¿Por qué el riesgo RSK-2026-CAM-03 sigue sin tratamiento? Porque no se le asignó un plan en el PTR GB1-PTR-01.",
        "¿Por qué no se asignó? Porque el riesgo se registró después del corte del PTR y no hubo revisión extraordinaria.",
        "¿Por qué no hubo revisión extraordinaria? Porque la metodología GB1-MET-RSK-01 solo prevé revisión anual.",
        "¿Por qué solo anual? Porque al incorporar las filiales (RR 0142/0143-2025) no se ajustó la metodología.",
        "¿Por qué no se ajustó? Porque el cambio de alcance multisede no pasó por la planificación de cambios (cl. 6.3)."],
        "La ampliación multisede no activó la planificación de cambios ni la revisión extraordinaria de riesgos."),
    "H-02": ("Tecnología", [
        "¿Por qué persisten TES-GEN-01/02? Porque los cajeros siguen usándolas por turnos.",
        "¿Por qué las usan? Porque el sistema legacy de caja no admite sesiones nominales simultáneas por ventanilla.",
        "¿Por qué no se cambió el sistema? Porque la CAPA-2022-002-04 se cerró con una circular y no con un cambio técnico.",
        "¿Por qué se cerró así? Porque el cierre no exigió medir la eficacia (reincidencia) antes de declararla cerrada.",
        "¿Por qué no se exigió? Porque el procedimiento de 2022 no tenía el paso de verificación de eficacia por el OSI."],
        "El sistema de caja legacy obliga a compartir cuentas y la CAPA anterior se cerró sin verificar eficacia."),
    "H-03": ("Procedimiento", [
        "¿Por qué la portabilidad es parcial? Porque el desarrollo P-118 está detenido.",
        "¿Por qué está detenido? Porque no tiene desarrollador asignado desde mayo de 2026.",
        "¿Por qué no lo tiene? Porque el backlog de la OTI prioriza solo por pedido del área usuaria.",
        "¿Por qué solo por pedido? Porque no existe un criterio que priorice los requisitos legales de privacidad.",
        "¿Por qué no existe? Porque la matriz GB2-MAT-LEG-01 no está enlazada a la gestión de la demanda de la OTI."],
        "La gestión de la demanda de la OTI no prioriza los requisitos legales de privacidad."),
    "H-04": ("Procedimiento", [
        "¿Por qué las filiales no alimentan el tablero? Porque el job ETL falló en julio de 2026.",
        "¿Por qué nadie lo detectó? Porque el job no tiene alertas ni un responsable de monitoreo.",
        "¿Por qué no tiene responsable? Porque GB8-PRC-IND-01 asigna la medición pero no la operación de la carga.",
        "¿Por qué no la asigna? Porque el procedimiento se escribió para una sola sede con carga manual.",
        "¿Por qué no se actualizó? Porque la incorporación de filiales no revisó los procedimientos de medición."],
        "Los procedimientos de medición no asignan la operación y el monitoreo de la carga multisede."),
    "H-05": ("Gobierno", [
        "¿Por qué CI-2024-11 no avanza? Porque las licencias MDM vencieron en junio de 2026.",
        "¿Por qué vencieron? Porque la renovación no se incluyó en el presupuesto 2026.",
        "¿Por qué no se incluyó? Porque las iniciativas de mejora no tienen línea presupuestal recurrente.",
        "¿Por qué no la tienen? Porque el plan GB6-MEJ-01 registra el costo inicial y no el costo de operación.",
        "¿Por qué solo el inicial? Porque la plantilla de iniciativa no exige costo total de propiedad."],
        "El plan de mejora no exige planificar el costo total de operación (licencias recurrentes) de cada iniciativa."),
    "H-06": ("Procedimiento", [
        "¿Por qué 12 docentes externos acceden sin MFA? Porque se les dio acceso VPN por excepción.",
        "¿Por qué por excepción? Porque estaban en el extranjero y no podían recoger un token físico.",
        "¿Por qué no hubo alternativa? Porque el procedimiento de altas VPN solo contempla token físico.",
        "¿Por qué la excepción no venció? Porque las excepciones no tienen fecha de caducidad ni revisión.",
        "¿Por qué no la tienen? Porque no existe un procedimiento de gestión de excepciones de acceso."],
        "No existe un procedimiento de gestión de excepciones de acceso con caducidad y alternativas de MFA."),
    "H-07": ("Tecnología", [
        "¿Por qué los blobs no están cifrados? Porque la fase 2024 solo cifró índices.",
        "¿Por qué solo índices? Porque el motor legacy DBF no soporta cifrado transparente de blobs.",
        "¿Por qué no se migró? Porque la migración CI-2026-16 a PostgreSQL está planificada para 2027.",
        "¿Por qué no hubo control compensatorio? Porque el alcance de la fase 2024 no evaluó los blobs como PII.",
        "¿Por qué no se evaluó? Porque el inventario GB5-INV-ACT-01 no clasificaba los vouchers escaneados como PII."],
        "El inventario de activos no clasificó los vouchers escaneados como PII y el motor legacy no los cifra."),
    "H-08": ("Gobierno", [
        "¿Por qué vencieron 20 CAPAs? Porque no tuvieron seguimiento semanal ni escalamiento oportuno.",
        "¿Por qué no lo tuvieron? Porque el semáforo RAG se revisaba solo en la revisión por la dirección (anual).",
        "¿Por qué solo anual? Porque GB6-PRC-NC-01 no fija la frecuencia de seguimiento ni el umbral de escalamiento.",
        "¿Por qué no lo fija? Porque la versión 3.0 se centró en la recertificación y no en la operación continua.",
        "¿Por qué no se corrigió antes? Porque los cierres no medían eficacia y el problema no era visible."],
        "El procedimiento de NC no fija frecuencia de seguimiento, umbral de escalamiento ni medición de eficacia."),
}

# CAPAs de transición 2025 vencidas (completan las 20 del plan de cierre semanal)
CAPAS_2025_VENCIDAS = [
    ("CAPA-25-003-02", "Actualizar avisos de privacidad de admisión al D.S. 016-2024-JUS", "quispe", "2026-06-30"),
    ("CAPA-25-003-05", "Inscribir el banco de datos de planillas de filiales en el RNPDP", "quispe", "2026-07-31"),
    ("CAPA-25-003-07", "Revisar contratos de encargados de biométricos descentralizados", "salinas", "2026-08-15"),
    ("CAPA-25-003-09", "Aplicar la política de retención a CV de convocatorias CAS 2019–2022", "torres", "2026-08-31"),
    ("CAPA-25-003-11", "Implantar el registro de accesos a la base de admisión", "zarate", "2026-09-10"),
    ("CAPA-25-003-12", "Señalizar zonas de videovigilancia en Camaná y Majes", "huarca", "2026-09-30"),
    ("CAPA-25-003-14", "Documentar la EIPD de la admisión con biométricos", "salinas", "2026-10-15"),
    ("CAPA-25-003-16", "Capacitar a operadores de planillas en notificación de incidentes", "paredes", "2026-10-31"),
]

# Muestra para la verificación de eficacia por reincidencia (CAPA-26-004-18)
MUESTRA_EFICACIA = [
    ("CAPA-2022-002-04", "Cuentas genéricas de Tesorería", "Circular de prohibición", "Usuarios TES-GEN activos",
     "0 cuentas genéricas", "2 cuentas activas", "No eficaz", "Reincidencia → CAPA-26-004-04"),
    ("CAPA-24-002-01", "Avisos de privacidad en admisión digital", "Aviso publicado en admision.unsa.edu.pe",
     "Formularios con aviso vigente", "100 %", "100 % (14/14)", "Eficaz", "—"),
    ("CAPA-24-002-03", "Respaldo de planillas sin cifrar", "Cifrado AES-256 del respaldo", "Respaldos cifrados",
     "100 %", "100 % (52/52)", "Eficaz", "—"),
    ("CAPA-24-002-06", "Atención ARCO fuera de plazo", "Portal ARCO-P y alertas", "Solicitudes atendidas en plazo",
     "≥ 95 %", "97 % (68/70)", "Eficaz", "—"),
    ("CAPA-24-002-08", "Accesos de personal cesado", "Baja automática desde RR. HH.", "Cuentas de cesados activas",
     "0", "0", "Eficaz", "—"),
    ("CAPA-25-001-02", "USB con padrón en Camaná (HIST-2025-01)", "Bloqueo de USB por GPO", "Equipos con USB habilitado",
     "0", "9 laptops de filial sin MDM", "No eficaz", "Depende de CI-2024-11 → CAPA-26-004-11"),
    ("CAPA-25-001-04", "Consentimiento de postulantes", "Casilla no premarcada", "Formularios sin premarcado",
     "100 %", "100 %", "Eficaz", "—"),
    ("CAPA-25-001-07", "Contratos de encargados sin cláusulas", "Adenda tipo", "Encargados con adenda firmada",
     "100 %", "83 % (10/12)", "Parcial", "Seguimiento en GB5-PRV-ENC-01"),
    ("CAPA-25-002-01", "Capacitación de nuevos ingresos", "Módulo virtual obligatorio", "Nuevos ingresos capacitados",
     "≥ 90 %", "92 %", "Eficaz", "—"),
    ("CAPA-25-002-05", "Notificación de incidentes a la ANPD", "Plantilla y flujo de 48 h", "Incidentes notificados en plazo",
     "100 %", "Sin incidentes notificables en el período", "Pendiente", "Re-medir en 2027-Q1"),
]


def persona(clave):
    return PERSONAS[clave]
