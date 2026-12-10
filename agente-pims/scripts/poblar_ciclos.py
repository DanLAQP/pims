"""Puebla la base con más ciclos CAPA de la UNSA a partir de los exportes del sistema PIMS (carpeta para_poblar/).

Los planes los redactó Claude en desarrollo (no se gasta la cuota de Gemini), pero NO se escriben directo en la base:
pasan por las mismas herramientas del agente (listar_brechas, buscar_nc_similares, crear_plan, finalizar_plan,
dictaminar_acciones, dictaminar_plan) y por los validadores de calculos.py. «El modelo propone, el código decide»:
si un plan no cumple GB6-PRC-NC-01 el script se detiene con el error de la herramienta.

Ciclos que crea (en orden cronológico, para que el paso 3 encuentre los planes de ciclos anteriores):
  AUD-2026-009 (AUD-2023-001) · AUD-2026-010 (AUD-2024-001) · AUD-2026-011 (AUD-2024-002) ·
  AUD-2026-012 (AUD-2025-001) · Incidentes GB4 2025–2026 con datos personales (INC-001, INC-011, INC-033, INC-035)
No importa AUD-2026-013: sus hallazgos son los de AUD-2026-004, que ya es el ciclo #1 (sería un duplicado).
Es idempotente: omite los ciclos cuyos hallazgos ya existen.

Uso (desde agente-pims/, con el servidor detenido o sin flujos en curso):
    python scripts/poblar_ciclos.py [--dir ../para_poblar]
"""
import argparse
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

D = date.fromisoformat
NOTA_DESARROLLO = ("Planes elaborados por Claude en desarrollo (sin consumir la cuota de Gemini) a partir del exporte "
                   "del PIMS; cada plan pasó por las herramientas del planificador y los validadores de GB6-PRC-NC-01.")
DPO = "Oficina de Protección de Datos Personales"
OTI = "Oficina de Tecnologías de Información"
OCI = "Órgano de Control Institucional"


def A(descripcion, responsable, plazo, evidencia, soles):
    return {"descripcion": descripcion, "responsable": responsable, "plazo_dias": plazo,
            "evidencia_cierre": evidencia, "presupuesto_soles": soles}


def S(fecha, estado, fundamento, cerrar="todas", contencion=True, medicion=""):
    """Seguimiento: fecha, acciones con evidencia (índices 0..n o 'todas'), dictamen del verificador."""
    return {"fecha": D(fecha), "estado": estado, "fundamento": fundamento, "cerrar": cerrar,
            "contencion": contencion, "medicion": medicion}


# =============================================================================== ciclos y planes
CICLOS = [
    # ------------------------------------------------------------------ 2023: consolidación del SGPI
    {"auditoria": "AUD-2026-009", "inicio": "2023-05-26", "planes": [
        dict(tipo="correctiva", titulo="Datos de salud en Bienestar: EIPD del módulo psicológico e inventario de "
             "historias clínicas en papel", brechas=["H-01", "H-02"], causa_categoria="Procedimiento",
             causa="El procedimiento de cambios de sistemas no obliga a reevaluar la EIPD ni a inventariar los soportes "
                   "físicos cuando un servicio empieza a tratar datos de salud",
             porques=["La EIPD de bienestar caducó y las historias en papel se archivaron sin inventario.",
                      "Nadie la reevaluó al incorporar el módulo psicológico.",
                      "El cambio se gestionó como mejora de software, sin intervención del DPO.",
                      "El procedimiento de cambios no tiene un disparador de privacidad para datos sensibles."],
             contencion="Restringir el acceso al sótano del pabellón S al personal del Servicio de Salud con registro "
                        "de llaves", contencion_dias=5,
             acciones=[A("Reevaluar la EIPD del sistema de bienestar con el módulo de atención psicológica",
                         "Oficina de Bienestar Universitario", 35, "EIPD-BIE-2023 v2 aprobada por el DPO", 0),
                       A("Inventariar y trasladar las historias clínicas en papel al archivo clínico con control de "
                         "acceso", "Servicio de Salud Universitaria", 50, "Inventario SALPAPEL-2023 firmado", 4500),
                       A("Agregar al procedimiento de cambios la regla «nuevo tratamiento de datos de salud = "
                         "reevaluar EIPD»", DPO, 60, "Procedimiento de gestión de cambios v2 aprobado", 0)],
             indicador="Tratamientos de datos de salud con EIPD vigente y soportes físicos inventariados",
             meta="2 de 2 (100 %)", metodo="Revisión documental del DPO y muestreo del archivo clínico",
             verificacion_dias=60,
             nc_similares="Revisé la bitácora GB6-REG-NC-01 y el muestreo de eficacia: no hay CAPAs anteriores "
                          "sobre EIPD de bienestar ni archivo clínico. Primer ciclo con estos hallazgos.",
             cambios_sgpi="Procedimiento de gestión de cambios (disparador EIPD); RAT institucional (módulo "
                          "psicológico)",
             seguimiento=[S("2023-07-20", "Cerrada", "Las tres acciones presentan su evidencia: EIPD v2, inventario "
                            "firmado y procedimiento de cambios v2. Queda pendiente medir la eficacia."),
                          S("2023-09-18", "Eficaz", "La medición (2 de 2 tratamientos con EIPD vigente y 2,140 HC "
                            "inventariadas sin faltantes en el muestreo) alcanza la meta del 100 %.",
                            medicion="2 de 2 tratamientos con EIPD vigente; muestreo de 60 HC sin faltantes")]),
        dict(tipo="correctiva", titulo="Plazos ARCO-P de egresados y transferencia internacional del Centro de "
             "Idiomas", brechas=["H-03", "H-04"], causa_categoria="Procedimiento",
             causa="Ni el trámite ARCO-P ni la contratación de plataformas tienen un control que dispare la "
                   "intervención del DPO: los plazos se calculan a mano sin alertas y las compras de servicios en la "
                   "nube no pasan por evaluación de transferencia",
             porques=["Tres cancelaciones superaron el SLA y una plataforma extranjera se contrató sin evaluación.",
                      "El tramitador no vio el vencimiento y el Centro de Idiomas no consultó al DPO.",
                      "Los plazos se llevan en hojas sueltas y la directiva de compras no menciona transferencias.",
                      "No existe un flujo que asigne alertas ni una lista de verificación de privacidad en compras."],
             contencion="Atender las 3 cancelaciones atrasadas de egresados y notificar a los titulares",
             contencion_dias=3,
             acciones=[A("Implementar el semáforo de SLA ARCO-P con alertas al 50 % y 80 % del plazo legal", DPO,
                         60, "Tablero SLA-ARCO v1 operativo", 6000),
                       A("Evaluar la transferencia internacional de la plataforma de exámenes y firmar la adenda",
                         "Centro de Idiomas", 75, "Informe TRANSF-IDI-2023 y adenda firmada", 0),
                       A("Capacitar a los tramitadores ARCO-P en el cómputo de plazos", DPO, 120,
                         "Actas del taller PLAZOS-2023", 1500)],
             indicador="Solicitudes ARCO-P atendidas dentro del plazo legal", meta="≥ 95 % en el trimestre",
             metodo="Reporte trimestral del tablero SLA-ARCO", verificacion_dias=90,
             nc_similares="Revisé la bitácora y el histórico de incidentes: INC-028 (2023, plataforma de idiomas) es "
                          "el incidente que originó el hallazgo H-04; no hay CAPA anterior sobre plazos ARCO-P.",
             cambios_sgpi="Procedimiento ARCO-P (cómputo de plazos y alertas); directiva de contratación TIC "
                          "(evaluación de transferencias)",
             seguimiento=[S("2023-09-30", "Cerrada", "Tablero SLA-ARCO operativo, adenda firmada y taller ejecutado; "
                            "las tres evidencias se aceptan."),
                          S("2024-01-05", "Eficaz", "La medición del trimestre oct–dic 2023 (97 %) supera la meta "
                            "del 95 % y la adenda de transferencia está vigente.",
                            medicion="97 % (64 de 66 solicitudes) dentro del plazo en oct–dic 2023")]),
        dict(tipo="correctiva", titulo="Respaldos del sistema académico y cifrado de medios extraíbles en Admisión",
             brechas=["H-05", "H-07"], causa_categoria="Tecnología",
             causa="Los equipos de Admisión permiten copiar padrones a USB sin cifrado porque no existe una política "
                   "técnica de medios extraíbles, y el respaldo académico se da por bueno sin pruebas de restauración "
                   "programadas",
             porques=["Circularon USB con padrones sin cifrar y el respaldo se probó una sola vez en 2022.",
                      "Los equipos no bloquean la escritura en USB y no hay calendario de restauraciones.",
                      "La configuración de estaciones no incluye controles de medios ni de continuidad.",
                      "No hay una política técnica de medios extraíbles ni un plan de pruebas de respaldo aprobado."],
             contencion="Retirar y custodiar los USB ADM-2023-03 y ADM-2023-07 y borrar de forma segura las copias",
             contencion_dias=2,
             acciones=[A("Desplegar el cifrado USB obligatorio (BitLocker To Go) en los 40 equipos de Admisión", OTI,
                         120, "Reporte BITL-ADM-2023: 40 de 40 equipos", 8000),
                       A("Programar y ejecutar dos restauraciones de prueba al año del respaldo académico", OTI, 90,
                         "Actas REST-BK-2023-Q2 y Q3", 0)],
             indicador="Equipos de Admisión con cifrado USB forzado y restauraciones exitosas",
             meta="40/40 equipos y 2/2 restauraciones", metodo="Consola de gestión y actas de restauración",
             verificacion_dias=60,
             nc_similares="Revisé el histórico de incidentes: INC-015 (2019, USB con padrón en laboratorio FIPS-2) "
                          "quedó sin CAPA técnica; este plan atiende por primera vez la causa en Admisión.",
             cambios_sgpi="Política de uso de medios extraíbles (nueva); plan de continuidad (pruebas de "
                          "restauración)",
             seguimiento=[S("2023-09-22", "Cerrada", "Cifrado desplegado en 40/40 equipos y dos restauraciones con "
                            "acta; se aceptan ambas evidencias."),
                          S("2023-11-21", "Eficaz", "La medición (40/40 equipos y 2/2 restauraciones) cumple la meta. "
                            "Alcance verificado: sede Arequipa (las filiales no estaban en el alcance de 2023).",
                            medicion="40/40 equipos con BitLocker To Go; 2/2 restauraciones exitosas")]),
        dict(tipo="correctiva", titulo="Concientización del personal CAS y reporte trimestral de eventos al comité",
             brechas=["H-06", "H-08"], causa_categoria="Gobierno",
             causa="El programa de concientización y el reporte de eventos no tienen un calendario aprobado por el "
                   "comité, por lo que dependen de la disponibilidad de cada oficina",
             porques=["Solo el 54 % del CAS se capacitó y el reporte del primer trimestre no llegó al comité.",
                      "Las charlas y los reportes se programan cuando cada oficina puede.",
                      "El comité de seguridad no aprobó un calendario anual con responsables."],
             contencion="No requiere: observaciones sin exposición de datos personales",
             acciones=[A("Ejecutar 4 charlas descentralizadas de concientización para el personal CAS",
                         "Oficina de Recursos Humanos", 120, "Registro de asistencia CAP-2023", 3000),
                       A("Fijar en el calendario del comité el punto trimestral de eventos de seguridad", OTI, 45,
                         "Actas COM-SEG de Q2 y Q3 2023", 0)],
             indicador="Cobertura de concientización del CAS y reportes trimestrales presentados",
             meta="≥ 85 % del CAS y 2 de 2 reportes", metodo="Registros de asistencia y actas del comité",
             verificacion_dias=60,
             nc_similares="Revisé la bitácora y el muestreo de eficacia: sin CAPAs anteriores sobre cobertura de "
                          "concientización ni sobre el reporte al comité.",
             cambios_sgpi="Programa anual de concientización 2023; calendario del comité de seguridad",
             seguimiento=[S("2023-09-29", "Cerrada", "Charlas ejecutadas y punto trimestral incorporado; evidencias "
                            "aceptadas."),
                          S("2023-11-28", "Eficaz", "La medición (91 % del CAS y reportes Q2 y Q3 presentados) supera "
                            "la meta.", medicion="91 % del CAS capacitado; 2 de 2 reportes presentados")]),
    ]},
    # ------------------------------------------------------------------ 2024: vigilancia 2 + D.S. 016-2024-JUS
    {"auditoria": "AUD-2026-010", "inicio": "2024-09-20", "planes": [
        dict(tipo="correctiva", titulo="Notificación de brechas a la ANPD dentro de 48 horas", brechas=["H-02"],
             causa_categoria="Procedimiento",
             causa="No existe un procedimiento de notificación de brechas con roles y plantillas: cada incidente se "
                   "escala por correo y la decisión de notificar espera al Rectorado",
             porques=["El simulacro BR-2024-06 tardó 96 horas en notificar.",
                      "La decisión de notificar esperó la firma del Rectorado.",
                      "No hay un rol designado ni una plantilla de notificación a la ANPD.",
                      "El procedimiento de incidentes no se actualizó al art. 32 del D.S. 016-2024-JUS."],
             contencion="Designar al DPO como decisor único de notificación mientras se aprueba el procedimiento",
             contencion_dias=3,
             acciones=[A("Aprobar el procedimiento PRC-BR-2024 con plantilla de notificación a la ANPD", DPO, 45,
                         "PRC-BR-2024 aprobado por resolución", 0),
                       A("Ejecutar un simulacro de brecha con medición de tiempos por etapa", OTI, 75,
                         "Informe del simulacro BR-2024-11", 2500)],
             indicador="Horas entre la detección y la notificación a la ANPD (simulacro)", meta="≤ 48 h",
             metodo="Simulacro cronometrado con acta del DPO", verificacion_dias=45,
             nc_similares="Revisé GB4-REG-INC-01: INC-023 (2022, inyección SQL en admisión) se notificó sin plazo "
                          "definido y no generó CAPA. No hay CAPA previa sobre plazos de notificación.",
             cambios_sgpi="PRC-BR-2024 (nuevo); GB4-PRC-INC-01 (enlace a la notificación ANPD)",
             seguimiento=[S("2024-11-08", "Cerrada", "Procedimiento aprobado y simulacro ejecutado; ambas "
                            "evidencias se aceptan."),
                          S("2024-12-20", "Eficaz", "El simulacro de verificación notificó en 41 h, por debajo de la "
                            "meta de 48 h.", medicion="41 h desde la detección (simulacro BR-2024-12)")]),
        dict(tipo="correctiva", titulo="Adecuación del RAT, del registro de cesiones y de la retención al "
             "D.S. 016-2024-JUS", brechas=["H-01", "H-05", "H-08"], causa_categoria="Documentación",
             causa="Al entrar en vigor el D.S. 016-2024-JUS no se hizo una revisión sistemática del RAT, del registro "
                   "de cesiones ni de la política de retención: cada documento se actualiza solo cuando alguien nota "
                   "el desfase",
             porques=["El RAT, el registro de cesiones y la política de retención estaban desactualizados.",
                      "Nadie revisó estos documentos tras el nuevo reglamento.",
                      "La matriz de cumplimiento legal no tiene revisión periódica ni dueño.",
                      "El control de documentos no vincula los cambios normativos con los registros afectados."],
             contencion="No requiere: brecha documental sin tratamiento ilícito en curso",
             acciones=[A("Registrar al encargado de digitalización DIG-2024-02 en el RAT con su matriz de accesos",
                         DPO, 35, "RAT-2024 v5 y matriz DIG-2024-02", 0),
                       A("Discriminar las categorías de datos en el registro de cesiones a la SUNEDU", DPO, 90,
                         "Registro CES-2024 v2 categorizado", 0),
                       A("Actualizar la política de retención al D.S. 016-2024-JUS", "Oficina de Asesoría Jurídica",
                         120, "POL-RET-2024 aprobada en Consejo Universitario", 0),
                       A("Asignar dueño y revisión semestral a la matriz de cumplimiento legal",
                         "Oficina de Asesoría Jurídica", 150, "Matriz legal 2024-2 con fecha de revisión", 0)],
             indicador="Registros del SGPI alineados al D.S. 016-2024-JUS", meta="3 de 3 y matriz legal revisada",
             metodo="Auditoría documental del DPO", verificacion_dias=60,
             nc_similares="Revisé la bitácora: no hay CAPAs anteriores sobre el RAT ni el registro de cesiones; "
                          "es el primer ciclo con el D.S. 016-2024-JUS vigente.",
             cambios_sgpi="RAT institucional; registro de cesiones; POL-RET-2024; matriz de cumplimiento legal",
             seguimiento=[S("2025-02-14", "Cerrada", "Las cuatro acciones tienen evidencia: RAT v5, registro de "
                            "cesiones v2, POL-RET-2024 y matriz legal revisada."),
                          S("2025-04-15", "Eficaz", "La auditoría documental encontró 3 de 3 registros alineados y la "
                            "matriz con revisión vigente: se cumple la meta.",
                            medicion="3 de 3 registros alineados; matriz legal revisada en 2025-03")]),
        dict(tipo="correctiva", titulo="Gestión de accesos: DBA externo en la revisión y bajas en 5 días",
             brechas=["H-03", "H-07"], causa_categoria="Procedimiento",
             causa="Las cuentas de terceros y los ceses no están conectados al flujo de Recursos Humanos: las bajas "
                   "se tramitan en papel y la revisión de privilegios parte de un listado que solo incluye personal "
                   "de planta",
             porques=["Las bajas tardan 21 días y la revisión omitió al DBA externo.",
                      "Las solicitudes de baja viajan en papel y el listado de revisión excluye a terceros.",
                      "RRHH no comunica ceses ni contratos de terceros a TI de forma automática.",
                      "El procedimiento de altas y bajas no está integrado a planillas ni a contratos."],
             contencion="Revisar y deshabilitar las cuentas del DBA externo y de los ceses pendientes",
             contencion_dias=2,
             acciones=[A("Incluir las cuentas de terceros en la revisión semestral de accesos privilegiados", OTI, 60,
                         "Revisión ACC-2024-H2 firmada", 0),
                       A("Implementar el flujo digital de altas y bajas conectado a planillas",
                         "Oficina de Recursos Humanos", 130, "Flujo AB-DIG-2025 en producción", 9000)],
             indicador="Tiempo medio de baja de accesos tras el cese", meta="≤ 5 días",
             metodo="Muestreo de 40 ceses", verificacion_dias=60,
             nc_similares="Revisé el histórico de incidentes: INC-021 (2021, ex-CAS con acceso 3 meses tras su cese) "
                          "es antecedente de la misma causa; su contención fue puntual y no se abrió CAPA.",
             reincidencia_de="INC-021 (2021)",
             cambios_sgpi="Procedimiento de altas y bajas de usuarios; revisión semestral de privilegios",
             seguimiento=[S("2025-01-31", "Cerrada", "Revisión H2 con terceros y flujo digital en producción; se "
                            "aceptan las evidencias."),
                          S("2025-03-28", "Eficaz", "El muestreo de 40 ceses dio 4,6 días, por debajo de la meta de 5.",
                            medicion="4,6 días promedio (n = 40, feb–mar 2025)")]),
        dict(tipo="correctiva", titulo="Aviso de videovigilancia y accesibilidad del portal ARCO-P",
             brechas=["H-04", "H-06"], causa_categoria="Gobierno",
             causa="Los avisos y el portal se diseñan sin revisión del DPO ni criterios de accesibilidad porque no "
                   "existe una lista de verificación de privacidad para las piezas dirigidas al titular",
             porques=["El cartel cita una base legal derogada y el portal no es accesible para invidentes.",
                      "Las piezas se publicaron sin revisión del DPO.",
                      "No hay una lista de verificación de privacidad y accesibilidad para piezas al titular."],
             contencion="No requiere: observaciones sin afectación de derechos en curso",
             acciones=[A("Actualizar el cartel del ingreso principal con la base legal del D.S. 016-2024-JUS",
                         "Oficina de Seguridad y Vigilancia", 75, "Fotografía del cartel ING-01 v2024", 800),
                       A("Desplegar el portal ARCO-P accesible (WCAG 2.1 AA) con lector de pantalla", OTI, 300,
                         "Informe de accesibilidad WCAG del portal", 12000)],
             indicador="Piezas al titular conformes con la lista de privacidad y accesibilidad",
             meta="2 de 2", metodo="Revisión del DPO y prueba con lector de pantalla", verificacion_dias=60,
             nc_similares="Revisé la bitácora: sin CAPAs anteriores sobre avisos ni accesibilidad del portal ARCO-P.",
             cambios_sgpi="Lista de verificación de piezas al titular (nueva); procedimiento ARCO-P",
             seguimiento=[S("2024-12-06", "En curso", "El cartel actualizado se acepta; el portal accesible sigue en "
                            "desarrollo sin evidencia.", cerrar=[0], contencion=False)],
             escalado="2025-07-18"),
    ]},
    # ------------------------------------------------------------------ 2024: ciberseguridad y RAT
    {"auditoria": "AUD-2026-011", "inicio": "2024-11-22", "planes": [
        dict(tipo="correctiva", titulo="Cifrado en reposo de la base legacy de Tesorería", brechas=["H-01"],
             causa_categoria="Tecnología",
             causa="La base DBF/Clipper no soporta cifrado nativo y su migración a un motor con cifrado nunca se "
                   "planificó, por lo que la protección depende solo del perímetro de red",
             porques=["Las pensiones se almacenan sin cifrado en reposo.",
                      "El motor DBF/Clipper no permite cifrar tablas.",
                      "La migración del sistema de Tesorería no está en el plan de TI.",
                      "El sistema legacy no tiene dueño tecnológico que priorice su reemplazo."],
             contencion="Aislar la base legacy en el segmento TES-SEG con accesos nominativos auditados",
             contencion_dias=5,
             acciones=[A("Aislar la base legacy en un segmento con firewall y accesos nominativos",
                         "Oficina de Tesorería", 60, "Segmento TES-SEG y reglas de firewall", 7000),
                       A("Cifrar el volumen de la base de Tesorería con AES-256", OTI, 85,
                         "Informe de cifrado TES-DBF", 15000)],
             indicador="Datos de Tesorería cifrados en reposo (pensiones y vouchers)",
             meta="100 % del volumen (4.2 GB + blobs)", metodo="Inventario de volúmenes y prueba de lectura en "
             "crudo", verificacion_dias=60,
             nc_similares="Revisé la bitácora: CAPA-2022-002-04 (Tesorería) trató cuentas genéricas, no cifrado; no "
                          "hay reincidencia directa, pero es la misma área con controles débiles.",
             cambios_sgpi="Plan de tratamiento de riesgos GB1-PTR-01 (riesgo de Tesorería); inventario de activos",
             seguimiento=[S("2025-02-14", "Cerrada", "Segmento aislado y volumen principal cifrado; se aceptan ambas "
                            "evidencias."),
                          S("2025-04-15", "No eficaz", "La medición muestra que los blobs de vouchers escaneados "
                            "(1.1 GB) siguen en claro: 79 % del volumen cifrado frente a la meta del 100 %.",
                            medicion="79 %: 4.2 GB cifrados; blobs de vouchers (1.1 GB) sin cifrar")],
             escalado="2025-04-16"),
        dict(tipo="correctiva", titulo="Correlación SIEM de la Filial Camaná con el SOC Arequipa",
             brechas=["H-02"], causa_categoria="Gobierno",
             causa="La apertura de filiales no incluyó a Camaná en el alcance del contrato del SOC ni previó el "
                   "colector SIEM, porque el plan de apertura lo elaboró solo el área académica sin la OTI",
             porques=["Los eventos de Camaná no llegan al SOC.",
                      "La sede no tiene colector SIEM ni está en el contrato del SOC.",
                      "El plan de apertura de filiales no tuvo requisitos de TI ni de seguridad.",
                      "La OTI no participa en el comité de apertura de sedes."],
             contencion="Reenviar los registros críticos de Camaná al SOC por syslog sobre la VPN", contencion_dias=7,
             acciones=[A("Ampliar el alcance del contrato del SOC a la Filial Camaná", OTI, 45,
                         "Adenda del contrato SOC", 0),
                       A("Instalar y probar el colector SIEM de Camaná", "Filial Camaná", 90,
                         "Acta de instalación y prueba de 40 eventos/s", 48000)],
             indicador="Eventos de Camaná correlacionados en el SOC", meta="≥ 40 eventos/s y 100 % de fuentes "
             "críticas", metodo="Consola SIEM", verificacion_dias=60,
             nc_similares="Revisé la bitácora y el muestreo de eficacia: sin CAPAs anteriores sobre el SOC en "
                          "filiales (la sede Camaná se incorporó en 2024).",
             cambios_sgpi="Contrato SOC (alcance multisede); GB4-PRC-INC-01 (fuentes de la filial)",
             seguimiento=[S("2025-01-10", "En curso", "La adenda del SOC se acepta y la contención por syslog está "
                            "activa; el colector SIEM sigue pendiente de compra.", cerrar=[0])],
             escalado="2025-02-21"),
        dict(tipo="correctiva", titulo="MFA para el acceso remoto de docentes externos", brechas=["H-03"],
             causa_categoria="Tecnología",
             causa="La VPN institucional no está integrada con el proveedor de identidad que ofrece MFA y las altas "
                   "de docentes externos se hacen con cuentas locales del concentrador",
             porques=["46 docentes externos entran por VPN solo con contraseña.",
                      "Sus cuentas se crean en el concentrador VPN y no en el directorio.",
                      "La VPN no está federada con el proveedor de identidad institucional.",
                      "El procedimiento de altas de externos no exige pasar por el directorio."],
             contencion="Restringir la VPN de docentes externos al horario de clase y a los segmentos del aula "
                        "virtual", contencion_dias=5,
             acciones=[A("Integrar la VPN con el proveedor de identidad y exigir MFA", OTI, 90,
                         "Configuración VPN-IdP con MFA obligatorio", 6000),
                       A("Enrolar en MFA a los 46 docentes externos y eliminar las cuentas locales", OTI, 120,
                         "Reporte de enrolamiento MFA", 0)],
             indicador="Docentes externos con VPN y MFA activo", meta="46 de 46 (100 %)",
             metodo="Reporte del proveedor de identidad", verificacion_dias=60,
             nc_similares="Revisé la bitácora: sin CAPAs anteriores sobre MFA en VPN; INC-017 (2020, phishing a "
                          "RRHH) motivó la VPN obligatoria pero no el segundo factor.",
             cambios_sgpi="Política de identidad digital (MFA obligatorio para acceso remoto); procedimiento de altas "
                          "de externos",
             seguimiento=[S("2025-03-21", "Cerrada", "VPN federada con MFA y reporte de enrolamiento presentado; se "
                            "aceptan las evidencias."),
                          S("2025-05-20", "No eficaz", "La medición (38 de 46, 83 %) no alcanza la meta del 100 %: las "
                            "cuentas locales del semestre 2025-I se crearon sin pasar por el directorio.",
                            medicion="38 de 46 docentes externos con MFA (83 %)")],
             escalado="2025-05-21"),
        dict(tipo="correctiva", titulo="Videovigilancia de la Filial Majes en el RAT y en el almacén de exámenes",
             brechas=["H-04", "H-05"], causa_categoria="Procedimiento",
             causa="La integración de la Filial Majes en 2024 no tuvo una lista de verificación de privacidad: sus "
                   "cámaras no pasaron por el RAT ni por la revisión de cobertura",
             porques=["Nueve cámaras de Majes no están en el RAT y hay un punto ciego en el almacén de exámenes.",
                      "La instalación del CCTV la hizo la filial sin intervención del DPO.",
                      "No existe una lista de verificación de privacidad para incorporar sedes."],
             contencion="Custodia presencial del almacén de exámenes durante el proceso de admisión",
             contencion_dias=3,
             acciones=[A("Incorporar los 9 tratamientos de videovigilancia de Majes al RAT", DPO, 60,
                         "RAT-2025 v2 con cámaras MAJ-01 a MAJ-09", 0),
                       A("Reubicar la cámara e instalar luminaria en el almacén de exámenes", "Filial Majes", 120,
                         "Plano CCTV-MAJ-2025 sin puntos ciegos", 3500),
                       A("Aprobar la lista de verificación de privacidad para la incorporación de sedes (RAT y "
                         "videovigilancia)", DPO, 150, "Lista de verificación aprobada", 0)],
             indicador="Cámaras de Majes registradas en el RAT y sin puntos ciegos", meta="9/9 y 0 puntos ciegos",
             metodo="Inspección del DPO y plano CCTV", verificacion_dias=60,
             nc_similares="Revisé la bitácora y el histórico: sin CAPAs anteriores sobre videovigilancia de "
                          "filiales.",
             cambios_sgpi="RAT institucional; lista de verificación de incorporación de sedes (nueva)",
             seguimiento=[S("2025-04-11", "Cerrada", "RAT v2, plano sin puntos ciegos y lista de verificación "
                            "aprobada; evidencias aceptadas."),
                          S("2025-06-10", "Eficaz", "La inspección confirma 9 de 9 cámaras en el RAT y ningún punto "
                            "ciego: se alcanza la meta.", medicion="9/9 cámaras en el RAT; 0 puntos ciegos")]),
        dict(tipo="correctiva", titulo="Configuración segura de switches de filiales y refuerzo anti-phishing",
             brechas=["H-06", "H-07"], causa_categoria="Gobierno",
             causa="Ni el inventario de red de filiales ni la concientización práctica tienen un dueño con meta "
                   "medible, por lo que solo se ejecutan en la sede central",
             porques=["22 switches de filiales sin línea base y 23 % de clics en phishing simulado.",
                      "El inventario y las campañas se hicieron solo en la sede central.",
                      "Ningún rol tiene asignadas metas de configuración ni de phishing para filiales."],
             contencion="No requiere: sin incidente activo; se envía una alerta general al personal",
             acciones=[A("Inventariar los 22 switches de borde de filiales en el CMDB con línea base segura", OTI, 95,
                         "CMDB-SW-2025 conciliado", 0),
                       A("Ejecutar el refuerzo focalizado a reincidentes del phishing simulado",
                         "Oficina de Recursos Humanos", 110, "Reporte PHISH-2025-03", 2000)],
             indicador="Switches con línea base y tasa de clic en phishing simulado", meta="22/22 y ≤ 10 %",
             metodo="CMDB y campaña de verificación", verificacion_dias=45,
             nc_similares="Revisé el histórico: INC-017 (2020, phishing a RRHH) cerró con campaña de alerta pero sin "
                          "medición; no hay CAPA anterior con meta de clics.",
             cambios_sgpi="Programa de concientización (campañas medibles); CMDB de red",
             seguimiento=[S("2025-03-14", "Cerrada", "CMDB conciliado y campaña de refuerzo ejecutada; evidencias "
                            "aceptadas."),
                          S("2025-04-28", "Eficaz", "La medición (22/22 switches y 8,6 % de clics) cumple la meta.",
                            medicion="22/22 switches con línea base; 8,6 % de clics en PHISH-2025-03")]),
    ]},
    # ------------------------------------------------------------------ 2025: transición 27701:2025 + filiales
    {"auditoria": "AUD-2026-012", "inicio": "2025-09-05", "planes": [
        dict(tipo="correctiva", titulo="Dueños y evidencias de los controles nuevos de la transición 2025 en "
             "filiales", brechas=["H-01"], causa_categoria="Gobierno",
             causa="La transición a la ISO/IEC 27701:2025 se gestionó desde la sede central sin enlaces SGPI "
                   "designados en las filiales, así que los controles nuevos no tienen a quién asignarse",
             porques=["14 controles nuevos no tienen dueño en las filiales.",
                      "La matriz de transición solo asignó roles de la sede central.",
                      "Las filiales no tienen un enlace SGPI designado.",
                      "La estructura del SGPI (GB2-ORG-01) no contempla roles por sede."],
             contencion="Asignar temporalmente los 14 controles al Órgano de Control Institucional hasta designar "
                        "enlaces", contencion_dias=7,
             acciones=[A("Designar por resolución un enlace SGPI en cada filial", "Rectorado", 30,
                         "Resolución rectoral de enlaces SGPI", 0),
                       A("Asignar dueño a los 14 controles nuevos y actualizar la matriz TRANS-2025", OCI, 75,
                         "Matriz TRANS-2025 v2 con dueños", 0)],
             indicador="Controles nuevos de la transición con dueño y evidencia", meta="14 de 14",
             metodo="Revisión de la matriz de transición", verificacion_dias=60,
             nc_similares="buscar_nc_similares no halló planes anteriores sobre la transición 2025; CAPA-24-002-R02 "
                          "(SIEM Camaná, en ROJO) muestra el mismo patrón de filiales fuera del alcance.",
             cambios_sgpi="GB2-ORG-01 (enlaces SGPI por sede); matriz de transición TRANS-2025; SoA GB2-SOA-01",
             seguimiento=[S("2025-10-10", "En curso", "La contención (asignación temporal al OCI) y la resolución de "
                            "enlaces se aceptan; la matriz con 14 dueños sigue sin evidencia.", cerrar=[0])],
             escalado="2025-11-20"),
        dict(tipo="correctiva", titulo="Padrones y consentimientos de la Filial Camaná: custodia física y "
             "transmisión cifrada", brechas=["H-02", "H-03"], causa_categoria="Gobierno",
             causa="La Filial Camaná heredó un archivo en papel y un enlace de datos contratados sin requisitos de "
                   "seguridad, porque su apertura no pasó por una evaluación de impacto de privacidad",
             porques=["1,830 fichas sin inventario y padrones transmitidos sin túnel cifrado.",
                      "El archivo y el enlace se recibieron tal como estaban al abrir la filial.",
                      "La apertura de la filial no tuvo EIPD ni requisitos de seguridad.",
                      "El cifrado de medios de 2023 (CAPA-23-001-R03) se limitó a la sede Arequipa."],
             contencion="Trasladar los padrones solo en medios cifrados mientras no exista el túnel",
             contencion_dias=5,
             acciones=[A("Inventariar y custodiar las 1,830 fichas de consentimiento con control de acceso",
                         "Filial Camaná", 120, "Inventario CAM-FIS-2025 y registro de llaves", 3000),
                       A("Implementar el túnel cifrado dedicado Camaná–Arequipa para padrones", OTI, 150,
                         "Configuración y prueba del túnel IPsec", 18000)],
             indicador="Fichas inventariadas y transmisiones de padrones por canal cifrado",
             meta="1,830/1,830 y 100 % de transmisiones", metodo="Inventario y registros del túnel",
             verificacion_dias=60,
             nc_similares="buscar_nc_similares encontró CAPA-23-001-R03 (cifrado USB en Admisión): fue eficaz pero "
                          "solo en la sede Arequipa y no se extendió a filiales. Se registra como reincidencia.",
             reincidencia_de="CAPA-23-001-R03",
             cambios_sgpi="Política de medios extraíbles (alcance multisede); GB1-PTR-01 (riesgo del padrón de "
                          "Camaná)",
             seguimiento=[S("2025-09-09", "En curso", "La contención (padrones solo en medios cifrados) está "
                            "ejecutada; las acciones siguen en curso.", cerrar=[]),
                          S("2026-11-20", "Cerrada", "Inventario y túnel presentan evidencia; se aceptan. La eficacia "
                            "se verificará con el proceso de admisión 2027-I.")]),
        dict(tipo="correctiva", titulo="Incorporación de la Filial Majes al SGPI: inducción, RNPDP y consulta al "
             "DPO", brechas=["H-04", "H-07", "H-08"], causa_categoria="Procedimiento",
             causa="La lista de verificación de incorporación de sedes cubre solo RAT y videovigilancia: no obliga a "
                   "inducir al personal, renovar el RNPDP ni consultar al DPO antes de compras con datos biométricos",
             porques=["Personal CAS sin inducción, RNPDP vencido y compra biométrica sin el DPO.",
                      "La filial siguió la lista de verificación de sedes y estos puntos no estaban.",
                      "La lista de CAPA-24-002-R04 se diseñó solo para los hallazgos de videovigilancia."],
             contencion="No requiere: observaciones sin tratamiento ilícito en curso",
             acciones=[A("Ejecutar la inducción SGPI a los 37 CAS de Majes", "Filial Majes", 90,
                         "Lista IND-MAJ-2025 firmada", 1200),
                       A("Renovar la inscripción RNPDP del sistema CCTV de Majes", DPO, 120,
                         "Constancia RNPDP renovada", 0),
                       A("Aprobar la directiva de consulta previa al DPO en compras con datos biométricos",
                         "Oficina de Asesoría Jurídica", 200, "Directiva aprobada", 0)],
             indicador="Puntos de incorporación de Majes cumplidos", meta="3 de 3",
             metodo="Revisión del DPO", verificacion_dias=60,
             nc_similares="buscar_nc_similares encontró CAPA-24-002-R04 (Majes, eficaz): su lista de verificación "
                          "no incluía inducción, RNPDP ni compras; la NC reincide en la misma filial.",
             reincidencia_de="CAPA-24-002-R04",
             cambios_sgpi="Lista de verificación de incorporación de sedes v2; directiva de compras con datos "
                          "biométricos",
             seguimiento=[S("2026-03-20", "Cerrada", "Inducción, constancia RNPDP y directiva presentadas; se "
                            "aceptan."),
                          S("2026-05-19", "Eficaz", "La revisión confirma 3 de 3 puntos cumplidos (37/37 inducidos, "
                            "RNPDP vigente y una compra 2026 con consulta previa).",
                            medicion="3 de 3: 37/37 CAS inducidos, RNPDP vigente, compra 2026 con consulta previa")]),
        dict(tipo="correctiva", titulo="Cierre de las CAPAs de ciberseguridad 2024 y muestreo de filiales en el "
             "programa de auditoría", brechas=["H-05", "H-06"], causa_categoria="Gobierno",
             causa="El seguimiento de CAPAs y el programa de auditoría no tienen un tablero único con escalamiento "
                   "automático: las CAPAs vencidas solo se detectan en la auditoría siguiente",
             porques=["Ocho CAPAs de 2024 siguen abiertas y el programa 2025 no muestreó filiales.",
                      "Nadie revisó el avance de las CAPAs entre auditorías.",
                      "No existe un tablero único con semáforo y escalamiento.",
                      "El comité no recibe alertas de CAPAs vencidas."],
             contencion="Presentar al comité la lista de las 8 CAPAs 2024 abiertas con sus responsables",
             contencion_dias=7,
             acciones=[A("Incluir a las filiales en el muestreo del programa de auditoría 2026", OCI, 45,
                         "Programa PROG-AUD-2026 aprobado", 0),
                       A("Aprobar y ejecutar el plan de cierre de las 8 CAPAs con hitos mensuales", OCI, 80,
                         "Plan de cierre aprobado y actas de avance", 0)],
             indicador="CAPAs 2024 de ciberseguridad cerradas con eficacia", meta="8 de 8",
             metodo="Tablero GB8-KPI-TAB-01", verificacion_dias=45,
             nc_similares="buscar_nc_similares encontró CAPA-24-002-R02 (SIEM Camaná) y CAPA-24-002-R03 (MFA VPN) en "
                          "ROJO desde 2025: H-06 es consecuencia directa de que no se replantearon.",
             reincidencia_de="CAPA-24-002-R02",
             cambios_sgpi="Tablero GB8-KPI-TAB-01 (semáforo de CAPAs); programa de auditoría GB3-PRG-AUD-01",
             seguimiento=[S("2025-11-24", "Cerrada", "Programa 2026 con filiales y plan de cierre aprobado; "
                            "evidencias aceptadas."),
                          S("2026-01-15", "No eficaz", "La medición (3 de 8 CAPAs cerradas con eficacia) no alcanza la "
                            "meta de 8 de 8.", medicion="3 de 8 CAPAs 2024 cerradas con eficacia")],
             escalado="2026-01-16"),
    ]},
    # ------------------------------------------------------------------ 2025–2026: incidentes GB4 con datos personales
    {"incidentes": ["INC-033", "INC-035", "INC-011", "INC-001"], "inicio": "2026-11-10", "planes": [
        dict(tipo="correctiva", titulo="Padrón de postulantes de Camaná: tránsito y transferencia cifrados",
             brechas=["INC-033", "INC-035"], causa_categoria="Tecnología",
             causa="La Filial Camaná sigue moviendo padrones en USB y por canales sin cifrar porque el cifrado de "
                   "medios de 2023 se desplegó solo en Admisión de Arequipa y no hay un canal seguro de intercambio "
                   "con la sede central",
             porques=["Un USB con el padrón se extravió y otro padrón quedó expuesto.",
                      "Los padrones viajan en USB personales y por correo.",
                      "Los equipos de la filial no fuerzan el cifrado de medios.",
                      "El control de CAPA-23-001-R03 nunca se extendió a filiales y no existe un canal SFTP."],
             contencion="Bloquear la escritura en USB de los equipos de admisión de Camaná", contencion_dias=3,
             acciones=[A("Forzar BitLocker To Go en los equipos de admisión de Camaná y Majes", OTI, 45,
                         "Reporte de cumplimiento MDM de filiales", 6000),
                       A("Habilitar un canal SFTP cifrado para el intercambio de padrones con la sede central", OTI,
                         60, "Bitácora de transferencias SFTP", 4000),
                       A("Verificar el túnel de CAPA-25-001-R02 con una prueba de captura de tráfico",
                         "Filial Camaná", 75, "Informe de prueba del túnel", 0)],
             indicador="Transferencias de padrones de filiales por canal cifrado",
             meta="100 % y 0 exposiciones en la admisión 2027-I", metodo="Bitácora SFTP y GB4-REG-INC-01",
             verificacion_dias=60, dependencias="CAPA-26-004-R02",
             nc_similares="buscar_nc_similares: CAPA-23-001-R03 (cifrado USB, eficaz solo en Arequipa), "
                          "CAPA-25-001-R02 (túnel Camaná, cerrada sin verificar) y CAPA-26-004-R02 (riesgo "
                          "RSK-2026-CAM-03). Reincide el mismo modo de falla en la filial.",
             reincidencia_de="CAPA-23-001-R03",
             cambios_sgpi="Política de medios extraíbles (multisede); GB1-PTR-01 (RSK-2026-CAM-03); "
                          "GB4-PRC-INC-01",
             seguimiento=[S("2026-11-13", "En curso", "La contención (bloqueo de escritura USB en Camaná) se ejecutó "
                            "en plazo; las acciones siguen dentro del plazo.", cerrar=[])]),
        dict(tipo="correctiva", titulo="Phishing de suplantación del portal de matrícula (SIGA-UNSA)",
             brechas=["INC-011"], causa_categoria="Tecnología",
             causa="El dominio institucional no publica DMARC en modo rechazo y el acceso de estudiantes al SIGA "
                   "solo usa contraseña, así que una página clonada basta para capturar credenciales válidas",
             porques=["Estudiantes entregaron sus credenciales en un formulario falso.",
                      "El correo suplantado llegó a las bandejas sin ser rechazado.",
                      "El dominio no tiene DMARC en rechazo y el SIGA no pide segundo factor.",
                      "La política de identidad digital solo exige MFA al personal."],
             contencion="Revocar las credenciales comprometidas y bloquear el dominio falso y sus IP",
             contencion_dias=2,
             acciones=[A("Publicar DMARC en p=reject con SPF y DKIM alineados", OTI, 30,
                         "Reporte DMARC agregado sin fallas", 0),
                       A("Habilitar MFA para estudiantes en el SIGA-UNSA", OTI, 85,
                         "Reporte de enrolamiento ≥ 90 %", 12000),
                       A("Lanzar la campaña de alerta a estudiantes antes de la matrícula 2027-I",
                         "Dirección de Registro Académico", 60, "Comunicado y métricas de alcance", 1500)],
             indicador="Cuentas estudiantiles comprometidas por phishing en la matrícula 2027-I",
             meta="0 cuentas y DMARC en rechazo", metodo="GB4-REG-INC-01 y reportes DMARC",
             verificacion_dias=60,
             nc_similares="buscar_nc_similares: CAPA-24-002-R05 bajó los clics del personal a 8,6 %, pero no cubrió "
                          "a estudiantes ni controles técnicos de correo; no es reincidencia de la misma causa.",
             cambios_sgpi="GB4-PRC-INC-01 (playbook de phishing); política de identidad digital (MFA para "
                          "estudiantes)",
             seguimiento=[S("2026-11-12", "En curso", "Contención ejecutada: credenciales revocadas y dominio "
                            "bloqueado.", cerrar=[]),
                          S("2026-12-05", "En curso", "DMARC en rechazo con reporte sin fallas; se acepta la acción 1. "
                            "MFA y campaña dentro del plazo.", cerrar=[0])]),
        dict(tipo="correctiva", titulo="Sesiones abiertas de cuentas institucionales en laboratorios",
             brechas=["INC-001"], causa_categoria="Procedimiento",
             causa="Los equipos de laboratorio no cierran la sesión automáticamente y el reglamento de laboratorios "
                   "no obliga a bloquearla, por lo que las cuentas quedan abiertas entre turnos",
             porques=["Un estudiante intentó usar una cuenta institucional ajena.",
                      "La sesión del titular quedó abierta en el equipo.",
                      "Los equipos no tienen bloqueo por inactividad.",
                      "El reglamento de laboratorios no regula el cierre de sesión."],
             contencion="Aislar el equipo y rotar las credenciales de la cuenta afectada", contencion_dias=1,
             acciones=[A("Aplicar por GPO el bloqueo de sesión a los 10 minutos en todos los laboratorios", OTI, 30,
                         "Reporte de cumplimiento GPO", 0),
                       A("Actualizar el reglamento de laboratorios con el cierre obligatorio de sesión",
                         "Vicerrectorado Académico", 75, "Reglamento aprobado", 0)],
             indicador="Equipos de laboratorio con bloqueo automático de sesión", meta="100 % de los 12 laboratorios",
             metodo="Consola de GPO e inspección", verificacion_dias=45,
             nc_similares="buscar_nc_similares: CAPA-24-001-R03 (bajas en 5 días) es eficaz y trata otra causa "
                          "(ceses); sin reincidencia.",
             cambios_sgpi="Reglamento de laboratorios; línea base de estaciones (bloqueo de sesión)",
             seguimiento=[S("2026-11-11", "En curso", "Contención ejecutada: equipo aislado y credenciales rotadas.",
                            cerrar=[])]),
    ]},
]


# =============================================================================== proceso
def _registrar(ev_id, agente, nombre, entrada, salida):
    from app.agentes.motor import registrar_traza
    registrar_traza(ev_id, agente, "herramienta", nombre, entrada, salida)


def _llamar(ev_id, agente, fn, ctx, **kw):
    r = fn(ctx, **kw)
    _registrar(ev_id, agente, fn.__name__, kw, r)
    if isinstance(r, dict) and r.get("error"):
        raise SystemExit(f"[{fn.__name__}] rechazado por el código: {r}")
    return r


def _crear_ciclo(org, exp_aud, exp_inc, spec):
    from app import calculos
    from app import importador_xlsx as ix
    from app.extensions import db
    from app.models import Evaluacion
    from app.routes import _firma

    if "auditoria" in spec:
        cod = spec["auditoria"]
        aud = next(a for a in ix.auditorias(exp_aud) if a["codigo"] == cod)
        brechas = ix.hallazgos_auditoria(exp_aud, cod)
        real = re.search(r"\[(AUD-\d{4}-\d{3})/H-", brechas[0]["hallazgo"])
        real = real.group(1) if real else cod
        origen = (f"{cod} ({real}) – {aud['nombre']} (exporte PIMS "
                  f"{exp_aud['meta'].get('fecha de generación', '')})")
        prefijo = ix.prefijo_capa(real)
    else:
        todos = {b["codigo"]: b for b in ix.hallazgos_incidentes(exp_inc)}
        brechas = [todos[c] for c in spec["incidentes"]]
        origen = (f"Reporte de incidentes GB4 – {', '.join(spec['incidentes'])} (exporte PIMS "
                  f"{exp_inc['meta'].get('fecha de generación', '')})")
        prefijo = ix.prefijo_capa("")
    ev = Evaluacion(organizacion_id=org.id, origen="importado", informe_origen=origen[:300],
                    fecha_inicio=D(spec["inicio"]), procedimiento=calculos.PROC_UNSA, prefijo_capa=prefijo)
    db.session.add(ev)
    db.session.commit()
    ix.crear_brechas(ev, brechas)
    firma = _firma(ev)
    previo = next((e for e in org.evaluaciones if e.id != ev.id and _firma(e) == firma), None)
    if previo:
        db.session.delete(ev)
        db.session.commit()
        print(f"  = ya existe como ciclo #{previo.id}: {origen[:70]}")
        return None
    return ev


def _planificar(ev, planes):
    from app.agentes import herramientas as H
    from app.agentes.motor import Contexto
    from app.agentes.orquestador import _fase
    from app.extensions import db

    ctx = Contexto(ev.id, "planificador", {})
    _fase(ev, "planificando", "Remedia elabora el plan de acción (procesado con Claude en desarrollo)")
    _llamar(ev.id, "planificador", H.listar_brechas, ctx)
    for p in planes:
        p = {k: v for k, v in p.items() if k not in ("seguimiento", "escalado")}
        _llamar(ev.id, "planificador", H.buscar_nc_similares, ctx, consulta=p["titulo"])
        r = _llamar(ev.id, "planificador", H.crear_plan, ctx, **p)
        print(f"  + {r['codigo']} · {r['riesgo']} · S/ {r['presupuesto_soles']:,} · {p['titulo'][:60]}")
    _llamar(ev.id, "planificador", H.ver_cobertura, ctx)
    criticos = [p.codigo for p in ev.planes if p.riesgo == "Alto"]
    _llamar(ev.id, "planificador", H.finalizar_plan, ctx,
            resumen=f"{len(ev.planes)} planes agrupados por causa raíz. Prioridad: "
                    f"{', '.join(criticos) or ev.planes[0].codigo}. {NOTA_DESARROLLO}")
    ev.tokens_entrada = ev.tokens_salida = 0
    ev.finalizado = datetime.now(timezone.utc)
    db.session.commit()
    _fase(ev, "completada", NOTA_DESARROLLO)


def _verificar(ev, planes):
    from app.agentes import herramientas as H
    from app.agentes.motor import Contexto
    from app.extensions import db
    from app.models import SeguimientoPlan

    for plan, spec in zip(ev.planes, planes):
        for s in spec.get("seguimiento", []):
            idx = range(len(plan.acciones)) if s["cerrar"] == "todas" else s["cerrar"]
            evid = {str(plan.acciones[i].id): plan.acciones[i].evidencia_cierre for i in idx
                    if plan.acciones[i].estado != "Cerrada"}
            seg = SeguimientoPlan(plan_id=plan.id, fecha=s["fecha"], contencion_ejecutada=s["contencion"],
                                  evidencias=evid, medicion=s["medicion"], procesamiento="procesando",
                                  comentario="Avance registrado por el responsable (poblado de desarrollo).")
            db.session.add(seg)
            db.session.commit()
            if seg.contencion_ejecutada and not plan.contencion_ejecutada and plan.contencion_dias:
                plan.contencion_ejecutada = seg.fecha
            ctx = Contexto(ev.id, "verificador", {"plan_id": plan.id, "seguimiento_id": seg.id})
            _llamar(ev.id, "verificador", H.ver_plan, ctx)
            if evid:
                _llamar(ev.id, "verificador", H.dictaminar_acciones, ctx, dictamenes=[
                    {"accion_id": int(k), "aceptada": True, "motivo": "Evidencia conforme a lo comprometido"}
                    for k in evid])
            _llamar(ev.id, "verificador", H.dictaminar_plan, ctx, estado=s["estado"], fundamento=s["fundamento"])
            seg.procesamiento = "listo"
            db.session.commit()


def _escalar(ev, planes):
    from app import calculos
    from app.agentes.orquestador import revisar_escalamientos
    from app.extensions import db

    nuevos = revisar_escalamientos(ev)
    for plan, spec in zip(ev.planes, planes):
        if plan.escalado and spec.get("escalado"):
            plan.escalado = D(spec["escalado"])  # fecha histórica en que el semáforo pasó a ROJO
    db.session.commit()
    rag = [calculos.rag_plan(p)[0] for p in ev.planes]
    print(f"  semáforo: {', '.join(f'{p.codigo}={c}' for p, c in zip(ev.planes, rag))}"
          + (f" · escalados ahora: {nuevos}" if nuevos else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dir", default=str(Path(__file__).resolve().parents[2] / "para_poblar"))
    args = ap.parse_args()
    carpeta = Path(args.dir)
    aud = next(carpeta.glob("audits_*.xlsx"))
    inc = next(carpeta.glob("incidents_*.xlsx"))

    from app import create_app
    from app import importador_xlsx as ix
    app = create_app(marcar_huerfanas=False)
    with app.app_context():
        from app.cli import organizacion_unsa
        org = organizacion_unsa()
        exp_aud, exp_inc = ix.leer_exporte(aud), ix.leer_exporte(inc)
        creados = 0
        for spec in CICLOS:
            nombre = spec.get("auditoria") or "Incidentes GB4"
            print(f"\n== {nombre}")
            ev = _crear_ciclo(org, exp_aud, exp_inc, spec)
            if ev is None:
                continue
            _planificar(ev, spec["planes"])
            _verificar(ev, spec["planes"])
            _escalar(ev, spec["planes"])
            creados += 1
            print(f"  ciclo #{ev.id} completado ({len(ev.planes)} planes)")
        print(f"\nCiclos nuevos: {creados}. Total de ciclos de la UNSA: {len(org.evaluaciones)}.")


if __name__ == "__main__":
    main()
