---
archivo: 2_Entradas_de_no_conformidades/GB3-INF-AUD-01-v10.00.pdf
titulo: Informe de Auditoría Interna del SGPI — AUD-2026-004
uso: Informe de auditoría AUD-2026-004: 8 hallazgos de origen de las CAPAs.
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Informe de Auditoría Interna del SGPI — AUD-2026-004
Código: GB3-INF-AUD-01
Versión: 10.0
Fecha de la versión: 2026-06-30
Creado por: C.P.C. Martín Salazar Paredes (Lead Macro Grupo B GB3 — Auditoría)
Revisado por: Ing. Raúl Condori Mamani (Jefe de Gestión de Calidad / Auditoría
Interna)
Aprobado por: Ing. Carlos M. Benítez (Oficial de Seguridad de la Información (OSI /
DPO))
Nivel de confidencialidad: Confidencial
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Historial de Revisiones del Documento:
Fecha Versión Creado por Descripción de los cambios
Versión inicial SGPI v1.0 — certificación 2019
2019-06-15 1.0 C.P.C. Martín Salazar Pa
redes
(sedes centrales Arequipa, admisión presencial +
planilla on-premise).
Ajuste operativo remoto COVID-19: admisión web
2019-12-12 2.0 C.P.C. Martín Salazar Pa
redes
y teletrabajo de planillas (VPN SSL + MFA); archi
vos físicos fuera de alcance.
Ajuste operativo remoto COVID-19: admisión web
2020-12-10 3.0 C.P.C. Martín Salazar Pa
redes
y teletrabajo de planillas (VPN SSL + MFA); archi
vos físicos fuera de alcance.
Ajuste operativo remoto COVID-19: admisión web
2021-12-15 4.0 C.P.C. Martín Salazar Pa
redes
y teletrabajo de planillas (VPN SSL + MFA); archi
vos físicos fuera de alcance.
v2.0 híbrida post-pandemia: admisión digital
2022-09-10 5.0 C.P.C. Martín Salazar Pa
redes
admision.unsa.edu.pe, controles en capa lógica y
de red.
v2.0 híbrida post-pandemia: admisión digital
2023-06-20 6.0 C.P.C. Martín Salazar Pa
redes
admision.unsa.edu.pe, controles en capa lógica y
de red.
Mantenimiento anual + adecuación progresiva al
2024-06-18 7.0 C.P.C. Martín Salazar Pa
redes
D.S. N° 016-2024-JUS.
Ampliación v3.0 a Filiales Camaná y El Pedregal
2025-03-15 8.0 C.P.C. Martín Salazar Pa
redes
(RR 0142/0143-2025): VPN IPSec y capturas bio
métricas descentralizadas.
Recertificación v3.0 ISO/IEC 27701:2025 standa
2025-10-28 9.0 C.P.C. Martín Salazar Pa
redes
lone: SoA Tablas A.1+A.3 (A.2 excluida), alcance
multi-sede.
Transición 27701:2025 pre-recertificación Nov–
2026-06-30 10.0 C.P.C. Martín Salazar Pa
redes
Dic 2026: congelamiento documental y cierre de
evidencias.
Índice de Contenidos
1. Objetivo, alcance y usuarios  … 4
1.1. Objetivo  … 4
1.2. Alcance  … 4
1.3. Usuarios  … 4
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
2. Documentos de referencia  … 4
3. Datos generales de la auditoría  … 4
4. Resumen ejecutivo de la evaluación  … 5
5. Cuadro RAG de hallazgos, evidencias y acciones  … 6
6. Recomendaciones de mejora  … 15
7. Conclusión y dictamen del Auditor Líder  … 15
8. Gestión de registros guardados en base a este documento  … 16
9. Validez y gestión de documentos  … 17
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
1. Objetivo, alcance y usuarios
1.1. Objetivo
El objetivo de este informe es documentar fehacientemente los resultados, hallazgos, evidencias obje
tivas y conclusiones de la auditoría interna del SGPI, incluyendo el resumen ejecutivo y el cuadro RAG
de hallazgos y acciones con responsables, correos, presupuestos y plazos.
1.2. Alcance
Este documento se aplica a todas las actividades del Sistema de Gestión de Privacidad de la Información
(SGPI) de la Universidad Nacional de San Agustín de Arequipa (UNSA), en los procesos de Admisión de
Pregrado y Planilla de Remuneraciones, sedes centrales de Arequipa y filiales de Camaná y El Pedregal
(Majes).
1.3. Usuarios
Dirigido a la Alta Dirección y miembros del Comité de Gobierno Digital y Privacidad, Auditor Líder y
equipo de auditores internos, Oficial de Seguridad de la Información (OSI / DPO), dueños de los procesos
auditados y auditores externos de certificación.
2. Documentos de referencia
• Norma ISO/IEC 27701:2025, Cláusulas 9.2 (Auditoría interna), 9.3 (Revisión por la dirección) y 10
(Mejora).
• Norma ISO 19011:2026 (Directrices para la auditoría de los sistemas de gestión).
• Ley N.° 29733 y Reglamento (D.S. 016-2024-JUS); RR 0142/0143-2025 (filiales Camaná y El Pedregal).
• Política de Privacidad de la Información de la UNSA (GB2-POL-01) y Alcance multisede (GB2-ALC-01).
• Declaración de Aplicabilidad Tablas A.1+A.3, A.2 excluida (GB2-SOA-01).
3. Datos generales de la auditoría
• Fecha del informe: 2026-11-11
• Período de la auditoría interna: 2026-09-14 al 2026-10-30 (interna)
• Quién realizó la auditoría interna: Ing. Miguel Ángel Paredes Núñez — Ing. Miguel Ángel Paredes
Núñez, CPC. Rosa Elena Díaz Cáceres, Ing. Fredy Omar Huarca Condori (enlace Majes)
• Criterios de la auditoría: ISO/IEC 27701:2025; D.S. 016-2024-JUS; GB8-KPI-TAB-01; GB4-REG-INC-01
(INC-013); GB6-REG-CAPA-01; directorio VPN-EXT-2026-11.
• Alcance de la auditoría: SGPI multisede 2026 (Arequipa, Camaná, Majes) bajo ISO/IEC 27701:2025;
seguimiento de CAPAs 2025. Áreas: Filial Camaná, Filial Majes, OTI, Tesorería, Recursos Humanos.
• Seguimiento de la auditoría: 10 acciones ROJO y 8 ÁMBAR en GB6-REG-CAPA-01; plan semanal de
20 CAPA vencidas hasta febrero 2027; recertificación externa noviembre–diciembre 2026.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
4. Resumen ejecutivo de la evaluación
La auditoría interna AUD-2026-004 (2026-09-14 al 2026-10-30), liderada por Ing. Miguel Ángel Paredes
Núñez, evaluó: SGPI multisede 2026 (Arequipa, Camaná, Majes) bajo ISO/IEC 27701:2025; seguimiento
de CAPAs 2025. Se registraron 8 hallazgos (M = no conformidad mayor, N = menor, O = observación):
2 mayores, 3 menores y 3 observaciones, con 18 acciones CAPA (0 VERDE, 6 ÁMBAR, 12 ROJO) por S/
291,200: 0 cerradas y 18 abiertas. La recertificación queda condicionada al plan semanal de 20 CAPA
vencidas.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
5. Cuadro RAG de hallazgos, evidencias y acciones
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
H-01/
[CAPA-2026-004-01] En
Ing. Paola An
ROJO [AUD-2026-004/H-01]
psalinasv@unsa.edu.peS/ 5,400 2026-11-20 ABIERTA
A1
ISO 27701:2025 6.4: se
lazar tratamiento al ries
drea Salinas Ve
constató que el riesgo
go RSK-2026-CAM-03
ga
RSK-2026-CAM-03 (pa
(padrón Camaná) con
drón Camaná) sigue sin
control del presen
tratamiento enlazado al
te informe Avance
presente informe. Evi
35%. Escalado: ESCALA
dencia objetiva: GB4-
DO 2026-11-27: vincula
REG-INC-01 / INC-013.
do a GB4-REG-INC-01 e
INC-013; OPDP exige cie
rre antes de la recertifi
cación; Rectorado en co
pia.
H-01/
[CAPA-2026-004-01B]
Ing. Paola An
ROJO [AUD-2026-004/H-01]
psalinasv@unsa.edu.pe S/ 96,000 2026-11-25 ABIERTA
A2
ISO 27701:2025 6.4: se
Renovar el convenio
drea Salinas Ve
constató que el riesgo
del SOC con monito
ga
RSK-2026-CAM-03 (pa
reo 24/7 para las 3 se
drón Camaná) sigue sin
des (vence 2026-12-31)
tratamiento enlazado al
Avance 10%. Escalado:
presente informe. Evi
ESCALADO 2026-11-24:
Abg. Mendoza (rmendo
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
dencia objetiva: GB4zap@unsa.edu.pe) ad
REG-INC-01 / INC-013.
vierte riesgo de interrup
ción del monitoreo; co
mité de selección citado
de urgencia.
H-01/
[CAPA-2026-004-01C]
Ing. Miguel Án
ÁMBAR [AUD-2026-004/H-01]
mparedesn@unsa.edu.pe S/ 4,300 2026-12-15 ABIERTA
A3
ISO 27701:2025 6.4: se
Actualizar el programa
gel Paredes Nú
constató que el riesgo
de auditoría 2027 con
ñez
RSK-2026-CAM-03 (pa
enfoque multisede y en
drón Camaná) sigue sin
transición 2025 Avance
tratamiento enlazado al
76%.
presente informe. Evi
dencia objetiva: GB4-
REG-INC-01 / INC-013.
H-02/
[CAPA-2026-004-02] Eli
CPC. Víctor Hu
vchave
ROJO [AUD-2026-004/H-02]
S/ 7,200 2026-10-10 ABIERTA
A1
ISO 27701:2025 7.4: se
minar definitivamente
go Chávez Agui
za@unsa.edu.pe
constató que persisten
las cuentas genéri
lar
cuentas genéricas de te
cas TES-GEN-01/02 re
sorería pese al compro
incidentes desde 2022
miso CAPA-2022-002-04
Avance 20%. Escalado:
(reincidencia). Evidencia
ESCALADO 2026-11-08:
objetiva: Usuarios TES-
Tesorería (vchave
GEN-01/02 activos.
za@unsa.edu.pe) alega
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
falta de terminales;
VADM debe autorizar 2
terminales; reincidencia
documentada por terce
ra vez.
H-02/
[CAPA-2026-004-02B]
María Fernan
ROJO [AUD-2026-004/H-02]
mfquispeh@unsa.edu.pe S/ 16,700 2026-10-20 ABIERTA
A2
ISO 27701:2025 7.4: se
Implementar el registro
da Quispe Hua
constató que persisten
de cesiones automatiza
mán
cuentas genéricas de te
do exigido por el D.S.
sorería pese al compro
016-2024-JUS art. 25
miso CAPA-2022-002-04
Avance 50%. Escalado:
(reincidencia). Evidencia
ESCALADO 2026-11-16:
objetiva: Usuarios TES-
OPDP observa 14 cesio
GEN-01/02 activos.
nes sin registrar; desa
rrollo a cargo de OTI con
entrega parcial al 50%.
H-02/
[CAPA-2026-004-02C]
CPC. Rosa Elena
rdiaz
ÁMBAR [AUD-2026-004/H-02]
S/ 3,600 2027-02-20 ABIERTA
A3
ISO 27701:2025 7.4: se
Documentar lecciones
Díaz Cáceres
cac@unsa.edu.pe
constató que persisten
aprendidas del ciclo de
cuentas genéricas de te
transición para la recerti
sorería pese al compro
ficación Avance 52%.
miso CAPA-2022-002-04
(reincidencia). Evidencia
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
objetiva: Usuarios TES-
GEN-01/02 activos.
H-03/
[CAPA-2026-004-03]
Ing. Carlos Al
czara
ROJO [AUD-2026-004/H-03]
S/ 24,500 2026-11-30 ABIERTA
A1
ISO 27701:2025 8.2: se
Completar el módulo
berto Zárate
tep@unsa.edu.pe
constató que el por
de portabilidad del por
Prado
tal ARCO-P web atien
tal ARCO-P web (dere
de solo 4 de 5 dere
cho P parcial) Avance
chos (portabilidad par
55%. Escalado: ESCALA
cial). Evidencia objetiva:
DO 2026-11-22: OTI re
Portal ARCO-P v2.3 bac
porta renuncia del fron
klog P-118.
tend; contratación CAS
en trámite en RRHH
(priosz@unsa.edu.pe).
H-03/
[CAPA-2026-004-03B]
Ing. Fredy Omar
fhuar
ROJO [AUD-2026-004/H-03]
S/ 13,500 2026-11-12 ABIERTA
A2
ISO 27701:2025 8.2: se
Capacitar al personal
Huarca Condori
cac@unsa.edu.pe
constató que el por
CAS nuevo de Majes
tal ARCO-P web atien
(52) antes del cierre del
de solo 4 de 5 dere
semestre 2026-II Avan
chos (portabilidad par
ce 35%. Escalado: ESCA
cial). Evidencia objetiva:
LADO 2026-11-17: coor
Portal ARCO-P v2.3 bac
dinador Majes (fhuar
klog P-118.
cac@unsa.edu.pe) solici
ta ponentes a Arequipa;
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
viáticos pendientes en
VADM.
H-04/
[CAPA-2026-004-04]
Ing. Carlos Al
czara
ROJO [AUD-2026-004/H-04]
S/ 8,900 2026-09-25 ABIERTA
A1
ISO 27701:2025 9.1: se
Reactivar la alimenta
berto Zárate
tep@unsa.edu.pe
constató que los indica
ción de indicadores de
Prado
dores de filiales no ali
filiales al tablero GB8mentan el tablero GB8-
KPI-TAB-01 Avance 15%.
KPI-TAB-01 desde julio
Escalado: ESCALADO
2026. Evidencia objetiva:
2026-11-06: SOC (psa
Tablero GB8 julio–octu
linasv@unsa.edu.pe) re
bre 2026.
porta ETL sin monitoreo;
tablero GB8 en ROJO 4
meses; informe a Recto
rado.
H-04/
[CAPA-2026-004-04B]
Mg. Carmen
ROJO [AUD-2026-004/H-04]
cfloresm@unsa.edu.pe S/ 10,800 2026-09-18 ABIERTA
A2
ISO 27701:2025 9.1: se
Corregir la segrega
Luz Flores Ma
constató que los indica
ción de funciones en
mani
dores de filiales no ali
el módulo de notas
mentan el tablero GB8-
(docente que aprue
KPI-TAB-01 desde julio
ba sus actas) Avance
2026. Evidencia objetiva:
28%. Escalado: ESCA
Tablero GB8 julio–octu
LADO 2026-11-09: Re
bre 2026.
gistro Académico (cflo
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
resm@unsa.edu.pe) re
porta resistencia de 6 do
centes; Consejo aprueba
segregación obligatoria.
H-05/
[CAPA-2026-004-05] Re
Mg. Nidia Luz
ROJO [AUD-2026-004/H-05]
ntorresb@unsa.edu.pe S/ 31,200 2026-11-10 ABIERTA
A1
ISO 27701:2025 10.1: se
tomar la mejora conti
Torres Begazo
constató que la mejo
nua CI-2024-11 (MDM
ra continua CI-2024-11
BitLocker filiales) dete
(MDM BitLocker filiales)
nida desde junio 2026
no registra avance des
Avance 40%. Escalado:
de junio 2026. Eviden
ESCALADO 2026-11-19:
cia objetiva: Expediente
renovación de licencias
CI-2024-11.
observada por logística;
expediente CI-2024-11
en ROJO; citación a OTI.
H-05/
[CAPA-2026-004-05B]
Ing. Miguel Án
ÁMBAR [AUD-2026-004/H-05]
mparedesn@unsa.edu.pe S/ 5,200 2026-12-28 ABIERTA
A2
ISO 27701:2025 10.1: se
Publicar el informe de
gel Paredes Nú
constató que la mejo
seguimiento multisede
ñez
ra continua CI-2024-11
con semáforo por sede y
(MDM BitLocker filiales)
control Avance 69%.
no registra avance des
de junio 2026. Eviden
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
cia objetiva: Expediente
CI-2024-11.
H-06/
[CAPA-2026-004-06] En
Ing. Luis Gui
ROJO [AUD-2026-004/H-06]
lluquecon@unsa.edu.pe S/ 6,400 2026-10-25 ABIERTA
A1
ISO 27701:2025 5.5: se
rolar en MFA a 12 docen
llermo Luque
constató que doce do
tes externos de posgrado
Condori
centes externos de pos
con acceso VPN vigente
grado mantienen acceso
a noviembre 2026 Avan
VPN sin MFA a noviem
ce 30%. Escalado: ESCA
bre 2026. Evidencia ob
LADO 2026-11-14: lista
jetiva: Directorio VPNnominal a decanos; blo
EXT-2026-11.
queo de no enrolados
el 2026-12-10 aprobado
por Consejo.
H-06/
[CAPA-2026-004-06B]
Ing. Miguel Án
ÁMBAR [AUD-2026-004/H-06]
mparedesn@unsa.edu.pe S/ 14,600 2027-01-25 ABIERTA
A2
ISO 27701:2025 5.5: se
Ejecutar el taller de tran
gel Paredes Nú
constató que doce do
sición 2025 para 30 audi
ñez
centes externos de pos
tores internos en forma
grado mantienen acceso
ción Avance 63%.
VPN sin MFA a noviem
bre 2026. Evidencia ob
jetiva: Directorio VPN-
EXT-2026-11.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
H-07/
[CAPA-2026-004-07] Ci
CPC. Víctor Hu
vchave
ROJO [AUD-2026-004/H-07]
S/ 23,400 2026-11-05 ABIERTA
A1
ISO 27701:2025 6.9: se
frar los blobs de vou
go Chávez Agui
za@unsa.edu.pe
constató que el cifrado
chers escaneados de te
lar
de la BD legacy de teso
sorería pendientes de
rería cubre índices pero
la fase 2024 Avance
no los blobs de vou
45%. Escalado: ESCA
chers escaneados. Evi
LADO 2026-11-21: de
dencia objetiva: TESORE
pende de la migración
RIA-DBF blobs 1.1 GB.
PostgreSQL; cronograma
conjunto TES-OTI exigido
por Rectorado.
H-07/
[CAPA-2026-004-07B] In
Ing. Fredy Omar
fhuar
ÁMBAR [AUD-2026-004/H-07]
S/ 7,800 2027-02-08 ABIERTA
A2
ISO 27701:2025 6.9: se
tegrar las evidencias de
Huarca Condori
cac@unsa.edu.pe
constató que el cifrado
filiales al repositorio do
de la BD legacy de teso
cumental con firma del
rería cubre índices pero
enlace Avance 54%.
no los blobs de vou
chers escaneados. Evi
dencia objetiva: TESORE
RIA-DBF blobs 1.1 GB.
H-08/
[CAPA-2026-004-08]
CPC. Rosa Elena
rdiaz
ROJO [AUD-2026-004/H-08]
S/ 4,800 2026-12-05 ABIERTA
A1
ISO 27701:2025 10.2: se
Presentar el plan de cie
Díaz Cáceres
cac@unsa.edu.pe
constató que veinte CA
rre de las 20 CAPAs ven
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
ID RAG Hallazgo y evidencia ob
Acción correctiva / CAPA Responsable Correo Presu
Plazo Estado
jetiva
puesto
PAs de transición 2025–
cidas con hitos semana
2026 vencieron sin cierre
les hasta febrero 2027
y requieren escalamien
Avance 25%. Escalado:
to a Rectorado. Eviden
ESCALADO 2026-11-28:
cia objetiva: Tablero RO
Rectorado exige plan con
JO nov-2026 (20).
hitos semanales; prime
ra rendición 2026-12-05
con los 20 responsables
en sala.
H-08/
[CAPA-2026-004-08B]
CPC. Rosa Elena
rdiaz
ÁMBAR [AUD-2026-004/H-08]
S/ 6,900 2027-01-30 ABIERTA
A2
ISO 27701:2025 10.2: se
Medir la eficacia de las
Díaz Cáceres
cac@unsa.edu.pe
constató que veinte CA
CAPAs cerradas 2024–
PAs de transición 2025–
2025 con muestreo
2026 vencieron sin cierre
de reincidencia Avance
y requieren escalamien
47%.
to a Rectorado. Eviden
cia objetiva: Tablero RO
JO nov-2026 (20).
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
6. Recomendaciones de mejora
1) Ejecutar el plan semanal de 20 CAPA con reporte a Rectorado (GB6-REG-CAPA-01). 2) Medir eficacia
de CAPA 2024–2025 con muestreo de reincidencia. 3) Publicar el informe multisede con semáforo por
sede y control (GB8-KPI-TAB-01).
7. Conclusión y dictamen del Auditor Líder
El seguimiento 2026 confirma riesgo de recertificación: 8 hallazgos con 10 acciones ROJO (20 CAPA
vencidas) y 8 ÁMBAR. Dictamen: NO CONFORME PARCIAL — el plan semanal hasta febrero 2027 y el
escalamiento a Rectorado son condición para la recertificación de diciembre 2026.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
8. Gestión de registros guardados en base a este documento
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
9. Validez y gestión de documentos
Este documento es válido hasta el 2029-06-29.
El propietario de este documento es el Auditor Líder del SGPI / OSI, que debe verificar, y si es necesario
actualizar, el documento por lo menos una vez al año.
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