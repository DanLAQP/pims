---
archivo: 2_Entradas_de_no_conformidades/GB4-REG-INC-01-v4.pdf
titulo: Registro Oficial de Incidentes de Privacidad (SGPI)
uso: Registro de incidentes: INC-013 enlazado a CAPA-26-004-01.
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Registro Oficial de Incidentes de Privacidad (SGPI)
Código: GB4-REG-INC-01
Versión: 4.0
Fecha de la versión: 2026-12-03
Creado por: Ing. Carlos M. Benítez (Oficial de Seguridad de la Información (OSI /
DPO))
Revisado por: Mg. Lucía Valdivia Paredes (Directora Universitaria de TIC (DUTIC))
Aprobado por: Dr. Hugo José Sánchez (Rector - Presidente del Comité SGPI)
Nivel de confidencialidad: Confidencial
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Historial de Revisiones del Documento:
Fecha Versión Creado por Descripción de los cambios
2019-04-15 1.0 Ing. Carlos M. Benítez Emisión inicial del formato de registro para la
certificación inicial ISO/IEC 27701:2019. Alcance:
Sedes Arequipa (Admisión y Planilla presencial).
2022-09-10 2.0 Ing. Carlos M. Benítez Actualización mayor post-pandemia: Incorpora
ción de campos para incidentes en plataformas
web (admision.unsa.edu.pe), accesos lógicos y
teletrabajo de personal.
2025-10-28 3.0 Ing. Carlos M. Benítez Recertificación bajo ISO/IEC 27701:2025 (segun
da edición): Integración de incidentes en Filial
Camaná y Filial El Pedregal (Majes), vectores de
terminales remotos y enlaces VPN.
2026-12-03 4.0 Ing. Carlos M. Benítez Homologación de codificación a Macrogrupo B
(G4 -> GB4) y articulación documental con los
equipos GB1–GB8 del SGPI UNSA.
Índice de Contenidos
1. Objetivo, alcance y usuarios  … 3
1.1. Objetivo  … 3
1.2. Alcance  … 3
1.3. Usuarios  … 3
2. Documentos de referencia  … 3
3. Estructura y Campos Obligatorios del Registro Forense (Guía B.3.12)  … 3
4. Resumen Ejecutivo del Libro de Registro (Periodos 2019 – 2026 (Homologación Macrogrupo B ISO/
IEC 27701:2025))  … 5
4.1. Indicadores de Desempeño Operacional y Cadena CAPA  … 7
5. Referencia al Artefacto Operativo Definitivo (Libro XLSX)  … 7
6. Gestión de registros guardados en base a este documento  … 7
7. Validez y gestión de documentos  … 8
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
1. Objetivo, alcance y usuarios
1.1. Objetivo
El objetivo de este documento es establecer y formalizar la carátula, especificación técnica y resumen
institucional del Registro Oficial de Incidentes de Privacidad y Brechas de PII de la Universidad Nacional
de San Agustín de Arequipa (UNSA), de conformidad con la Cláusula 8.1, el Control A.3.12 y las direc
trices forenses de la Guía B.3.12 de la norma internacional ISO/IEC 27701:2025.
1.2. Alcance
Abarca el registro sistemático de todos los eventos de seguridad y presuntas brechas que afecten datos
personales tratados en los procesos de Admisión de Pregrado y Planilla de Remuneraciones en las sedes
y filiales de la UNSA contempladas en la versión correspondiente.
1.3. Usuarios
Destinado al Equipo de Respuesta a Incidentes (CSIRT-UNSA), Oficial de Seguridad de la Información
(OSI / DPO), Dirección Universitaria de TIC (DUTIC), Rectorado y a los auditores de certificación.
2. Documentos de referencia
• ISO/IEC 27701:2025 — Cláusulas 8.1, 7.5.1, Controles A.3.11, A.3.12 y Guía B.3.12
• Ley N° 29733 — Ley de Protección de Datos Personales del Perú y su Reglamento
• Ley N° 30220 — Ley Universitaria del Perú
• GB4-PRC-INC-01 — Procedimiento Institucional de Respuesta a Incidentes de Privacidad
• GB4-REG-CAPA-01 — Registro de No Conformidades y Acciones Correctivas
• GB6-REG-CAPA-01 — Registro de acciones correctivas del Macrogrupo B (equipo GB6)
3. Estructura y Campos Obligatorios del Registro Forense (Guía B.3.12)
Conforme a lo estipulado en la Guía B.3.12 de ISO/IEC 27701:2025, ante la ocurrencia de cualquier
evento que afecte datos personales, debe mantenerse un registro documentado con información
suficiente para proveer informes regulatorios o forenses, estructurado en nueve (9) campos taxativos: 1. Descripción del incidente: Detalle pormenorizado del vector de exposición, causa raíz o fallo opera
cional que originó el evento.
2. Período de tiempo: Cronología fehaciente indicando fecha y hora de inicio del evento, detección
formal por el CSIRT, contención y cierre.
3. Consecuencias del incidente: Impacto potencial o materializado sobre la organización y sobre los
derechos y libertades de los titulares de datos personales.
4. Nombre del informante / reportante: Identidad de la persona, sistema automatizado o entidad
externa que detectó y notificó inicialmente el incidente.
5. A quién se informó el incidente: Registro formal de las instancias notificadas (CSIRT institucional,
DPO, directores de área y Rectorado).
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
6. Medidas adoptadas para resolver el incidente: Acciones inmediatas de contención, erradicación y
recuperación, consignando expresamente la persona a cargo y los datos recuperados.
7. Afectación específica sobre la PII: Constatación explícita sobre si el incidente resultó en:
• Indisponibilidad (unavailability)
• Pérdida (loss)
• Divulgación no autorizada (disclosure)
• Alteración no autorizada (alteration) de los datos personales.
8. Descripción de la PII comprometida: Categorías de datos (identificatorios, académicos, laborales,
financieros o biométricos/sensibles), estimación del número de titulares concernidos y volumen de
registros.
9. Medidas de notificación ejecutadas: Detalle de las notificaciones cursadas a la autoridad de control
(ANPD), a los titulares afectados o a terceros corresponsables, o justificación motivada de improce
dencia de notificación. Delimitación normativa de notificación de brechas (Guía B.3.12): Conforme a la Cláusula 8.1 y las di
rectrices normativas de la Guía B.3.12, los umbrales y plazos de notificación hacia la Autoridad Nacional
de Protección de Datos Personales (ANPD) y hacia los titulares son determinados objetivamente por
la institución mediante la evaluación del riesgo residual y la efectividad de las salvaguardas técnicas
(como el cifrado robusto de datos A.3.26). En estricto rigor normativo, el plazo genérico de 72 horas del
Reglamento General de Protección de Datos europeo (RGPD) constituye exclusivamente información
documental de referencia (Anexo D) y no rige como obligación en este SGPI.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
4. Resumen Ejecutivo del Libro de Registro (Periodos 2019 – 2026 (Homologación Macrogrupo B ISO/IEC
27701:2025))
ID Incidente Detección Severidad Categoría Titulares Concernidos Contención y Notificación GB4-INC-2019-001 2019-05-14 08:30 MEDIO Confidencialidad / Pa
18 postulantes ordinarios Contención: Destrucción certificada en microcor
pel impreso
te de listado físico.
Notificación: [EVALUADO_NO_REQUIERE]
42 docentes Facultad de So
(Sin fuga externa). GB4-INC-2019-002 2019-09-22 14:15 ALTO Confidencialidad / Co
Contención: Recall en Exchange y borrado confir
rreo masivo
ciales
mado por destinatarios.
Notificación: [NOTIFICADO_TITULARES]
1,240 postulantes inscritos
(Comunicación individual preventiva). GB4-INC-2022-001 2022-03-18 11:00 CRÍTICO Acceso no autorizado /
Contención: Hotfix en backend; rotación JWT ma
IDOR Web
online
siva y bloqueo de IP.
Notificación:
[NOTIFICADO_AUTORIDAD_ANPDP]
(Reporte formal a ANPD y aviso preventivo). GB4-INC-2022-002 2022-07-05 16:40 BAJO Disponibilidad / Fallo
0 (Sin impacto directo) Contención: Ejecución manual de réplica; hash
backup BD
SHA-256 verificado.
Notificación: [EVALUADO_NO_REQUIERE]
115 postulantes Filial Cama
(Evento operacional interno). GB4-INC-2025-001 2025-04-12 09:20 ALTO Confidencialidad / Sus
Contención: Bloqueo y borrado remoto vía MDM
tracción laptop
ná
Intune; disco cifrado BitLocker XTS-AES 256 veri
ficado por TPM.
Notificación: [EVALUADO_NO_REQUIERE]
(Cifrado impidió exfiltración de PII; sin riesgo resi
dual para los titulares).
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
48 trabajadores Filial El Pe
ID Incidente Detección Severidad Categoría Titulares Concernidos Contención y Notificación GB4-INC-2025-002 2025-08-20 15:10 MEDIO Integridad / Error sin
Contención: Pausa preventiva de dispersión ban
cronización
dregal
caria; conciliación telemática contra padrón Sis
gedo.
Notificación: [NOTIFICADO_TITULARES]
(Aviso transparente y rectificación sin perjuicio
patrimonial). GB4-INC-2025-003 2025-11-03 10:05 BAJO Confidencialidad / In
0 (Ataque frustrado) Contención: Bloqueo perimetral de dominios
tento Phishing
maliciosos en firewall y concientización a opera
dores.
Notificación: [EVALUADO_NO_REQUIERE]
(Intento bloqueado por defensas perimetrales).
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
4.1. Indicadores de Desempeño Operacional y Cadena CAPA
• Total de incidentes registrados en Periodos 2019 – 2026 (Homologación Macrogrupo B ISO/IEC
27701:2025): 7
• Incidentes contenidos y resueltos eficazmente: 100%
• Incidentes que requirieron notificación a titulares: 2
• Incidentes que requirieron notificación regulatoria a la ANPD: 1
• Incidentes contenidos sin riesgo residual para los titulares: 4
• Expedientes de Acciones Correctivas vinculados:
‣ GB4-CAPA-2025-01: Auditoría de cumplimiento de enrolamiento MDM y cifrado BitLocker en todas
las filiales. (registrado formalmente en GB4-REG-CAPA-01 bajo la Cláusula 10.2).
‣ GB4-CAPA-2025-02: Implementación de validación de doble firma digital en lotes de dispersión
bancaria. (registrado formalmente en GB4-REG-CAPA-01 bajo la Cláusula 10.2).
5. Referencia al Artefacto Operativo Definitivo (Libro XLSX)
Conforme a los requerimientos de auditoría forense de la Cláusula 8.1 y la protección de registros del
Control A.3.14, la base transaccional exhaustiva y detallada de cada evento —incluyendo los registros
horarios de conexión, volcados de tráfico, actas de trituración física, hashes de integridad forense
SHA-256 y certificados de borrado remoto— se gestiona y custodia de manera inmutable en la hoja de
cálculo OpenXML:
Archivo Electrónico Oficial de Registro Forense y Regulatorio:
GB4-REG-INC-01-registros.xlsx
Sincronizado con la hoja de cálculo institucional oficial en formato XLSX
Almacenamiento seguro bajo control de acceso RBAC del DPO | Integridad SHA-256
verificada
Este formato documental PDF oficial constituye la representación formal institucional para revisión por
la dirección y auditorías de certificación de Fase 1 y Fase 2, garantizando la perfecta sincronía entre la
gobernanza documental y el dataset técnico de incidentes.
6. Gestión de registros guardados en base a este documento
Nombre del registro Ubicación de ar
Persona respon
Controles para la protec
Tiempo de
chivo
sable del archivo
ción del registro
Bóveda digital
Oficial de Segu
Firma digital calificada, blo
10 años
retención Libro Maestro de Re
PIMS institucio
ridad de la In
queo de edición posterior e
gistro de Inciden
integridad SHA-256.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Nombre del registro Ubicación de ar
Persona respon
Controles para la protec
Tiempo de
chivo
sable del archivo
ción del registro
nal y repositorio
formación (OSI /
retención tes (GB4-REG-INC-01seguro DUTIC
-registros.xlsx)
Servidor seguro
Líder Técnico
Cadena de custodia forense,
5 años
DPO) Expedientes Forenses
WORM DUTIC /
CSIRT-UNSA
cifrado AES-256 y control de
y Actas de Contención
SGPI-CSIRT-Evi
acceso estricto.
por Incidente
dence
Repositorio digi
Oficial de Seguri
Acuse de recibo formal y res
10 años
Notificaciones a la Au
tal PIMS / Módu
dad / DPO
guardo con valor probatorio
toridad (ANPD) y Titu
lo Notificaciones
legal.
lares
7. Validez y gestión de documentos
Este documento es válido hasta el 2027-12-03.
El propietario de este documento es el Oficial de Seguridad de la Información (OSI / DPO), que debe
verificar, y si es necesario actualizar, el documento por lo menos una vez al año.
Al evaluar la efectividad y adecuación de este documento, es necesario tener en cuenta los siguientes
criterios:
• Cantidad de documentos obsoletos o desactualizados.
• Cantidad de documentos que no han sido distribuidos a los empleados para los que estaban desti
nados.
• Cantidad de documentos para los que no se lleva un registro o que no están archivados adecuada
mente.
Rector - Presidente del Comité SGPI
Dr. Hugo José Sánchez