---
archivo: 1_Procedimientos_y_registros_GB6/GB6-MEJ-01-v3.00.pdf
titulo: Plan de Mejora Continua del SGPI
uso: Plan de mejora continua (cl. 10.1): iniciativas ROJO que generan NC.
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Plan de Mejora Continua del SGPI
Código: GB6-MEJ-01
Versión: 3.0
Fecha de la versión: 2025-10-28
Creado por: Ing. Aldo Gutiérrez Ramos (Lead Macro Grupo B GB6 — Acciones
Correctivas)
Revisado por: Ing. Raúl Condori Mamani (Jefe de Gestión de Calidad / Auditoría
Interna)
Aprobado por: Ing. Carlos M. Benítez (Oficial de Seguridad de la Información (OSI /
DPO))
Nivel de confidencialidad: Confidencial
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Historial de Revisiones del Documento:
Fecha Versión Creado por Descripción de los cambios
Versión inicial SGPI v1.0 — certificación 2019
2019-08-20 1.0 Ing. Aldo Gutiérrez Ra
mos
(sedes centrales Arequipa, admisión presencial +
planilla on-premise).
v2.0 híbrida post-pandemia: admisión digital
2022-09-10 2.0 Ing. Aldo Gutiérrez Ra
mos
admision.unsa.edu.pe, controles en capa lógica y
de red.
Recertificación v3.0 ISO/IEC 27701:2025 standa
2025-10-28 3.0 Ing. Aldo Gutiérrez Ra
mos
lone: SoA Tablas A.1+A.3 (A.2 excluida), alcance
multi-sede.
Índice de Contenidos
1. Objetivo, alcance y usuarios  … 3
1.1. Objetivo  … 3
1.2. Alcance  … 3
1.3. Usuarios  … 3
2. Documentos de referencia  … 3
3. Mejora continua (Cl. 10.1) y planificación de cambios (Cl. 6.3)  … 3
4. Hoja de ruta de mejora continua  … 4
5. Seguimiento de la mejora  … 6
6. Gestión de registros guardados en base a este documento  … 7
7. Validez y gestión de documentos  … 8
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
1. Objetivo, alcance y usuarios
1.1. Objetivo
Hoja de ruta multisede (corte 2028-10-27): 7 iniciativas; adecuación D.S. N.° 016-2024-JUS concluida
VERDE, 3 ÁMBAR en curso y 3 ROJO (MDM filiales, túnel Camaná, tablero GB8) con escalamiento a
Rectorado.
1.2. Alcance
SGPI v3.0 multisede (Arequipa + Camaná y El Pedregal): MDM, túnel cifrado, MFA, DLP, tablero GB8 y
migración de BD legacy; cambio planificado Cl. 6.3.
1.3. Usuarios
Alta Dirección y Comité de Gobierno Digital y Privacidad, OSI / DPO, Auditor Líder, dueños de procesos
y coordinadores de filiales, auditores externos de certificación.
2. Documentos de referencia
• Norma ISO/IEC 27701:2025, Cláusula 10.2 (No conformidad y acciones correctivas) y control A.3.16.
• Ley N.° 29733 de Protección de Datos Personales y su Reglamento (D.S. N.° 016-2024-JUS).
• Política de Privacidad de la Información de la UNSA vigente y SoA (Tablas A.1 + A.3).
• Procedimiento de No Conformidades y Acciones Correctivas (GB6-PRC-NC-01).
• Informes de auditoría interna GB3 del período y Registro de incidentes GB4-REG-INC-01 (Grupo 4).
• Plan de Mejora Continua del SGPI (GB6-MEJ-01) y tablero GB8-KPI-TAB-01.
3. Mejora continua (Cl. 10.1) y planificación de cambios (Cl. 6.3)
La UNSA mejora continuamente la conveniencia, adecuación y eficacia del SGPI: corrige, previene
recurrencia, actualiza riesgos y oportunidades, y planifica cada cambio considerando su propósito,
consecuencias, recursos y responsables.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
4. Hoja de ruta de mejora continua
Iniciativa Cláusula Objetivo Responsable Presupues
Plazo Indicador Estado
to
CI-2024-10: Adecuación
10.1 Adecuación integral al
OSI / DPO + JURID S/ 11,800 2025-01-17 POL-RET-2024 aprobada
VERDE
D.S. 016-2024-JUS: avi
D.S. 016-2024-JUS: avi
en CU
sos, RAT, proc.
sos, RAT y procedimien
tos v2024
CI-2024-11: MDM
6.3 MDM con BitLocker en
DUTIC + Filiales S/ 31,200 2026-12-18 120 laptops filiales con
ROJO
BitLocker 120 laptops
120 laptops de filiales
MDM
Camaná y Majes
Camaná y Majes
CI-2024-12: DLP correo
6.3 DLP en correo institucio
CSIRT — S. Ramos S/ 29,800 2027-01-19 Reglas DLP en modo au
ÁMBAR
piloto para planillas y
nal fase piloto para pla
ditoría
padrones
nillas y padrones
CI-2025-13: Túnel cifra
6.3 Túnel cifrado dedicado
DUTIC — L. Valdi
S/ 27,600 2026-10-30 Túnel dedicado operati
ROJO
do enlace Camaná–Are
del enlace Camaná–Are
via
vo
quipa
quipa para padrones
CI-2025-14: MFA VPN
6.3 MFA obligatorio para
DUTIC + VACAD S/ 19,800 2026-12-22 % docentes externos en
ÁMBAR
docentes externos (46 +
VPN de docentes exter
rolados en MFA
38)
nos (46 pregrado + 38
posgrado)
CI-2026-15: Tablero
10.1 Tablero GB8-KPI-TAB-01
DUTIC + OSI S/ 8,900 2026-12-28 Filiales alimentando
ROJO
GB8-KPI-TAB-01 multi
multisede con alimenta
GB8-KPI-TAB-01
sede automático
ción automática de filia
les
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Iniciativa Cláusula Objetivo Responsable Presupues
Plazo Indicador Estado
to
CI-2026-16: Migración
6.3 Migración de la BD le
CONTAB + DUTIC S/ 64,500 2027-01-08 Migración PostgreSQL
ÁMBAR
BD legacy tesorería a
gacy de tesorería a Post
con cifrado total
PostgreSQL
greSQL con cifrado inte
gral
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
5. Seguimiento de la mejora
El OSI / DPO verifica trimestralmente el avance e informa a la Alta Dirección; las ROJO (CI-2024-11,
CI-2025-13, CI-2026-15) tienen plan de cierre semanal hasta febrero 2027 y generan NC en GB6-REG-
CAPA-01. Las 9 iniciativas 2020–2023 quedan VERDE cerradas.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
6. Gestión de registros guardados en base a este documento
Nombre del registro Ubicación de archi
Persona respon
Controles para la protección del registro Tiempo de
vo
sable del archivo
retención
Bóveda digital
Auditor Líder del
Firma digital calificada y archivo inmutable con hash SHA-256. 5 años
Expediente de auditoría
PIMS / Módulo Au
SGPI
interna del período
ditorías
Módulo CAPA PIMS
Oficial de Seguri
Bloqueo de edición tras cierre y trazabilidad de eficacia. 5 años
Bitácora CAPA y formu
(GB6-REG-CAPA-01)
dad de la Informa
larios de acciones co
ción (OSI / DPO)
rrectivas
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
7. Validez y gestión de documentos
Este documento es válido hasta el 2028-10-27.
El propietario de este documento es el Oficial de Seguridad de la Información (OSI / DPO), que debe
verificar, y si es necesario actualizar, el documento por lo menos una vez al año.
Al evaluar la efectividad y adecuación de este documento, es necesario tener en cuenta los siguientes
criterios:
• Cantidad de documentos obsoletos o desactualizados.
• Cantidad de documentos que no han sido distribuidos a los empleados para los que estaban desti
nados.
• Cantidad de documentos para los que no se lleva un registro o que no están archivados adecuada
mente.
Oficial de Seguridad de la Información (OSI /
DPO)
Ing. Carlos M. Benítez