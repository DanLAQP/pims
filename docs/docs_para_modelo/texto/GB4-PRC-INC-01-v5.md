---
archivo: 3_Procedimientos_relacionados/GB4-PRC-INC-01-v5.pdf
titulo: Procedimiento de Respuesta a Incidentes de Privacidad
uso: Respuesta a incidentes: contención que precede a la CAPA.
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Procedimiento de Respuesta a Incidentes de Privacidad
Código: GB4-PRC-INC-01
Versión: 5.0
Fecha de la versión: 2026-12-03
Creado por: Ing. Carlos M. Benítez (Oficial de Seguridad de la Información (OSI /
DPO))
Revisado por: Mg. Lucía Valdivia Paredes (Directora Universitaria de TIC (DUTIC))
Aprobado por: Dr. Hugo José Sánchez (Rector - Presidente del Comité SGPI)
Nivel de confidencialidad: Confidencial
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Historial de Revisiones del Documento:
Fecha Versión Creado por Descripción de los cambios
2019-04-15 1.0 Ing. Carlos M. Benítez Emisión inicial aprobada para la certificación ini
cial ISO/IEC 27701:2019 del SGPI UNSA. Alcance
restringido a sedes centrales Arequipa (Admisión
y Planillas presenciales).
2022-09-10 2.0 Ing. Carlos M. Benítez Actualización mayor post-pandemia: In
corporación de vectores web (portal
admision.unsa.edu.pe), accesos lógicos remotos,
teletrabajo administrativo vía VPN SSL y exclusión
de archivos físicos históricos.
2025-10-28 3.0 Ing. Carlos M. Benítez Recertificación bajo ISO/IEC 27701:2025 (segun
da edición, standalone PIMS): Expansión territo
rial a Filial Camaná y Filial El Pedregal (Majes),
protocolos de respuesta descentralizados, gestión
de terminales remotos (MDM/BitLocker) y enla
ces VPN IPSec multisede.
2026-11-23 4.0 Ing. Carlos M. Benítez Precisión operativa menor (PIMS 4.00): formaliza
ción del canal de reporte de la Filial Camaná (RR
0142-2025) — receptoría local en Coordinación
de sede con escalamiento al CSIRT en 30 minutos.
Sin cambio de alcance ni de controles SoA.
2026-12-03 5.0 Ing. Carlos M. Benítez Homologación de codificación a Macrogrupo B
(G4 -> GB4) y articulación documental con los
equipos GB1–GB8 del SGPI UNSA.
Índice de Contenidos
1. Objetivo, alcance y usuarios  … 4
1.1. Objetivo  … 4
1.2. Alcance  … 4
1.3. Usuarios  … 4
2. Documentos de referencia  … 4
3. Base Normativa y Criterio Institucional de Notificación  … 5
4. Estructura Organizativa y Responsabilidades ante Incidentes  … 5
5. Ciclo de Vida y Fases Operativas de Respuesta a Incidentes  … 5
5.1. Fase 1: Detección, Reporte y Registro Inicial  … 5
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
5.2. Fase 2: Triage, Categorías y Escala de Severidad  … 6
5.3. Fase 3: Contención Inmediata y Preservación Forense  … 6
5.4. Fase 4: Evaluación de Impacto y Criterios de Notificación (Guía B.3.12)  … 6
5.5. Fase 5: Erradicación y Recuperación Segura  … 7
5.6. Fase 6: Cierre del Incidente y Mejora Continua (Cláusula 10.2)  … 7
6. Gestión de registros guardados en base a este documento  … 7
7. Validez y gestión de documentos  … 7
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
1. Objetivo, alcance y usuarios
1.1. Objetivo
Definir y regular el proceso sistemático de gestión y respuesta integral ante eventos, incidentes de
seguridad de la información y brechas de datos personales (PII) bajo control de la UNSA, garantizando
la continuidad de los servicios y la protección de los derechos de los titulares de datos en todas las
sedes institucionales, conforme a la norma ISO/IEC 27701:2025 Cláusula 8.1, Controles A.3.11, A.3.12
y directrices de las Guías B.3.11 y B.3.12. La edición 2026-12-03 homologa la codificación al Macro
grupo B (serie GB4) y articula este procedimiento con la metodología de riesgos (GB1-MET-RSK-01), el
programa de auditoría (GB3-PRG-AUD-01), el RAT operativo (GB5-RAT-REG-01), la cadena CAPA (GB6-
REG-CAPA-01), los avisos y ARCO-P (GB7-AVI-PRV-01, GB7-PRC-ARC-01) y el tablero de indicadores
(GB8-KPI-TAB-01).
1.2. Alcance
Aplica de manera vinculante en: 1. Procesos en Alcance: Admisión de Pregrado Integral (inscripción
web, verificación biométrica facial y dactilar presencial en Arequipa y filiales) y Planilla de Remunera
ciones Multisede (personal docente y administrativo). 2. Sedes Geográficas: Sedes Centrales Arequipa
(Campus Ingenierías, Biomédicas y Sociales), Filial Camaná (Av. Costanera s/n, RR 0142-2025) y Filial
El Pedregal - Majes (Calle 4 s/n, RR 0143-2025). 3. Infraestructura: Nube privada híbrida, enlaces VPN
IPSec cifrados sitio a sitio y terminales corporativos administrados bajo MDM (Microsoft Intune) con
BitLocker XTS-AES 256.
1.3. Usuarios
Directores de Admisión y Personal, Coordinadores de Filial en Camaná y Majes, Analistas de Nómina,
Operadores Biométricos, Ingenieros de Soporte y miembros del Equipo CSIRT-UNSA.
2. Documentos de referencia
• Norma Internacional ISO/IEC 27701:2025 Cláusula 8.1, Controles A.3.11, A.3.12 y Guías B.3.11,
B.3.12.
• Ley N° 29733 de Protección de Datos Personales del Perú y su Reglamento (D.S. 003-2013-JUS).
• Resoluciones Rectorales N° 0142-2025-UNSA (Filial Camaná) y N° 0143-2025-UNSA (Filial El Pedregal
- Majes).
• Política de Privacidad de la Información (GB4-POL-01) y Matriz de Riesgos de Incidentes (GB4-RSK-
INC-01).
• Metodología de riesgos del Macrogrupo B (GB1-MET-RSK-01).
• Programa de auditorías del Macrogrupo B (GB3-PRG-AUD-01).
• Registro de Actividades de Tratamiento (GB5-RAT-REG-01).
• Registro de acciones correctivas del Macrogrupo B (GB6-REG-CAPA-01).
• Avisos de privacidad y procedimiento ARCO-P del Macrogrupo B (GB7-AVI-PRV-01, GB7-PRC-ARC-01).
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
• Tablero de indicadores del Macrogrupo B (GB8-KPI-TAB-01).
3. Base Normativa y Criterio Institucional de Notificación
Rige bajo la norma ISO/IEC 27701:2025 Cláusula 8.1, Cláusula 7.5.1 / 7.5.3, Controles A.3.11/A.3.12
y Guías de implementación B.3.11 / B.3.12. La UNSA ejerce la función exclusiva de Responsable del
Tratamiento de Datos Personales (PII Controller - Cl. 4.1).
CRITERIO DE NOTIFICACIÓN ORGANIZACIONAL (GUÍA B.3.12): Conforme a la Cláusula 8.1 y la Guía
B.3.12, los registros de brechas y las notificaciones hacia la autoridad administrativa nacional (ANPDP)
o los titulares se determinan en función de la severidad intrínseca y la efectividad de las medidas de
mitigación técnicas implementadas (ej. cifrado de discos XTS-AES 256 según A.3.26). NO aplica la regla
foránea de notificación en 72 horas del RGPD europeo (Anexo D).
4. Estructura Organizativa y Responsabilidades ante Incidentes
Instancia / Rol Competencias y Responsabilidades
Comité SGPI / Rectorado Dirección estratégica institucional, declaratoria de contingencia grave y
vocería oficial ante medios y autoridades.
Oficial de Seguridad / DPO Liderazgo técnico y legal del incidente, determinación de procedencia
de notificación regulatoria y articulación del registro GB4-REG-INC-01.
Operación 24/7 de monitoreo SIEM, contención perimetral, bloqueo
CSIRT-UNSA Central (DU
remoto de terminales comprometidos y análisis forense digital.
TIC)
Receptoría formal del canal de reporte de la Filial Camaná (Av. Costa
Coordinador de Filial Ca
nera s/n): recibe el reporte inicial, registra hora exacta de conocimiento,
maná (canal formal RR
ejecuta aislamiento físico preliminar y custodia de equipos locales, y
0142-2025)
escala al CSIRT central dentro de los 30 minutos.
Reporte inmediato al CSIRT de cualquier anomalía física o lógica en la
Coordinador de Filial (Ma
sede descentralizada, aislamiento físico preliminar y custodia de equi
jes)
pos locales.
Evaluación del impacto operativo en el servicio, suspensión preventiva
Responsables de Proceso
controlada de transacciones si existiere riesgo de corrupción de PII.
(Admisión y Planillas)
5. Ciclo de Vida y Fases Operativas de Respuesta a Incidentes
5.1. Fase 1: Detección, Reporte y Registro Inicial
Todo colaborador en Arequipa, Camaná o Majes que detecte un incidente debe comunicarlo dentro
de los 30 minutos de conocido al canal oficial csirt@unsa.edu.pe o a la línea directa de contingencia.
En la Filial Camaná rige además el canal formal de sede: el reporte se presenta ante la Coordinación
de Filial Camaná (Av. Costanera s/n, RR 0142-2025), que lo registra con hora exacta de conocimiento y
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
lo escala al CSIRT central dentro de los 30 minutos. Todo canal genera un ticket con marca de tiempo
precisa (awareness_at).
5.2. Fase 2: Triage, Categorías y Escala de Severidad
Clasificación estructurada de incidentes multisede según su severidad operativa y regulatoria:
Nivel Criterio de Impacto Escenario Típico SLA Conten
ción
Intrusión remota en base de datos central de ad
CRÍTICO Compromiso masi
30 minutos
vo de PII o acceso no
misión afectando postulantes de todas las sedes.
autorizado a la base
central de datos.
Robo de laptop de registro biométrico en Filial
ALTO Pérdida o sustrac
1 hora
ción de terminal
Camaná durante proceso de admisión, reporta
móvil con datos PII
do por el canal formal de sede.
en filiales.
Colisión de datos bancarios de personal entre la
MEDIO Desincronización de
4 horas
base de datos entre
VPN de Filial El Pedregal y la central.
filiales o errores de
nómina local.
Intento de suplantación bancaria por correo
BAJO Campaña de
8 horas
phishing o ataque
neutralizado en filtro perimetral sin víctimas.
perimetral bloquea
do automáticamen
te.
5.3. Fase 3: Contención Inmediata y Preservación Forense
1. Terminales Móviles y Filiales: En caso de pérdida o robo de equipo en filial (ej. Camaná o Majes),
el CSIRT ejecuta de inmediato el bloqueo y borrado remoto de credenciales vía MDM corporativo,
validando la vigencia del cifrado de disco BitLocker XTS-AES 256. 2. Redes y Enlaces VPN: En caso
de sospecha de tráfico malicioso en enlace inter-sedes, se aísla temporalmente el túnel IPSec de
la filial afectada, enrutando por canal de contingencia seguro. 3. Preservación Forense: Extracción
de bitácoras de firewall, logs de autenticación y preservación inalterable de evidencias conforme a
ISO 19011:2026.
5.4. Fase 4: Evaluación de Impacto y Criterios de Notificación (Guía B.3.12)
El DPO institucional elabora el dictamen de notificación considerando: 1. Efectividad del Cifrado: Si
el dispositivo comprometido contaba con cifrado robusto no vulnerado (BitLocker), la probabilidad de
daño a los titulares es calificada como nula, registrándose el estado como EVALUADO_NO_REQUIERE ante
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
la ANPDP. 2. Afectación Efectiva: Si se acredita acceso no autorizado a datos sensibles o remunerativos,
se formula notificación formal a la ANPDP Perú y se cursa comunicación directa a los titulares involu
crados (NOTIFICADO_TITULARES).
5.5. Fase 5: Erradicación y Recuperación Segura
Aislamiento definitivo del vector, remediación de brechas en terminales móviles vía MDM, regeneración
de certificados VPN IPSec y rotación general de credenciales comprometidas.
5.6. Fase 6: Cierre del Incidente y Mejora Continua (Cláusula 10.2)
Todo incidente atendido debe asentarse en el Registro GB4-REG-INC-01 (tanto en su formato Typst
como en la matriz XLSX generada por script Bun). Asimismo, se abre formalmente la Solicitud de Acción
Correctiva en GB4-REG-CAPA-01 bajo la Cláusula 10.2 para asegurar la erradicación definitiva de la causa
raíz. La cadena CAPA se articula con el registro del equipo GB6 (GB6-REG-CAPA-01) y los indicadores de
incidentes con el tablero GB8-KPI-TAB-01.
6. Gestión de registros guardados en base a este documento
Nombre del registro Ubicación de archi
Persona respon
Controles pa
Tiempo de
vo
sable del archivo
ra la protección
retención
del registro
Repositorio PIMS
Equipo CSIRT-UN
Control de ac
10 años
Registro Oficial de
GESTITEL (9 campos
SA / DPO
ceso por roles
Incidentes (GB4-REG-
B.3.12)
(RBAC), firma di
INC-01 / XLSX)
gital y respaldo
cifrado.
Plataforma Institu
Oficial de Seguri
Control de ac
5 años
Registro y Cadena de Ac
cional SGPI
dad / DPO
ceso por roles
ciones Correctivas (GB4-
(RBAC), firma di
REG-CAPA-01)
gital y respaldo
cifrado.
Almacenamiento Ci
Líder CSIRT / DU
Control de ac
5 años
Bitácora de Eventos
frado WORM DUTIC
TIC
ceso por roles
SIEM y Reportes Foren
(RBAC), firma di
ses Multisede
gital y respaldo
cifrado.
7. Validez y gestión de documentos
Este documento es válido hasta el 2027-12-03.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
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