---
archivo: 3_Procedimientos_relacionados/GB4-REG-CAPA-01-v4.pdf
titulo: Apéndice: Formulario para medidas correctivas
uso: Formulario de medidas correctivas (apéndice).
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Apéndice: Formulario para medidas correctivas
Código: GB4-REG-CAPA-01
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
2019-04-15 1.0 Ing. Carlos M. Benítez Emisión inicial aprobada para la certificación ini
cial ISO/IEC 27701:2019 en sedes centrales Are
quipa.
2022-09-10 2.0 Ing. Carlos M. Benítez Actualización post-pandemia incorporando inci
dentes en canales digitales y teletrabajo.
2025-10-28 3.0 Ing. Carlos M. Benítez MAYOR_CAPA :: Recertificación bajo ISO/IEC
27701:2025 :: Cadena CAPA multisede integrando
Filial Camaná y Filial El Pedregal (Majes), gestión
MDM de laptops y controles anti-phishing.
2026-12-03 4.0 Ing. Carlos M. Benítez Homologación de codificación a Macrogrupo B
(G4 -> GB4) y articulación documental con los
equipos GB1–GB8 del SGPI UNSA.
Índice de Contenidos
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Medida correctiva nro. CAPA-2025-01 VERDE
Descripción de la no-conformidad:
Desplazamiento de dos laptops de admisión hacia Filial Camaná sin validación de cifrado completo
de disco.
No-conformidad identificada en:
Nombre de la persona que identi
Firma:
ficó la no-conformidad:
Inspección de Seguridad DUTIC
Firma registrada en
en Filiales (Cláusula 8.1 / Control
PIMS
Ing. Carlos M. Benítez (OSI / DPO)
A.3.11)
Causa de la no-conformidad:
Ausencia de política MDM de enrolamiento previo para equipos portátiles asignados a sedes
descentralizadas.
Si ya existe una no conformidad similar, indique aquí su Medida correctiva Nro.:
No registra antecedente en sedes descentralizadas (expansión territorial 2025).
¿Es necesario tomar medidas correctivas? SÍ - NO (marcar con un círculo)
( X ) SÍ ( ) NO
Medida correctiva a implementar:
Desplegar política de grupo MDM obligatoria que bloquea arranque sin TPM 2.0 y aplica BitLocker
XTS-AES 256 en todo equipo institucional.
¿Quién debe estar informado sobre la medida implementada?:
Coordinación Filial Camaná, Filial Majes y Soporte Técnico DUTIC.
Aprobado por:
Fecha límite para la implementa
Persona responsable
ción:
de la implementa
Dr. Hugo José Sánchez (Rector)
ción:
2025-05-30
Dr. Marcos Cárde
nas López (Coordina
dor Filial Camaná) /
DUTIC
Medida correctiva implementada el: 2025-05-22 Firma:
Firma registrada en
PIMS
Efectividad de la medida implementada revisada el: 2025-09-15
Firma:
Auditoría remota confirma 100% de terminales de Camaná y Majes debi
Firma registrada en
damente cifrados y monitoreados en consola MDM. Estado: CERRADA.
PIMS
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Si es necesario realizar cambios al documento, especifíquelos aquí:
Firma:
Actualización de política de dispositivos móviles en GB4-POL-01 y SoA
Firma registrada en
control A.3.11.
PIMS
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Medida correctiva nro. CAPA-2025-02 VERDE
Descripción de la no-conformidad:
Recepción de solicitud de actualización de cuenta bancaria vía correo simple sin validación cripto
gráfica en Sisgedo.
No-conformidad identificada en:
Nombre de la persona que identi
Firma:
ficó la no-conformidad:
Auditoría de Procesos de Nómina
Firma registrada en
(Cláusula 9.2)
PIMS
Lic. Martha Elena Córdova (Subdi
rectora de Personal)
Causa de la no-conformidad:
Inexistencia de flujo forzoso de cotejo de integridad previo a la remisión de la interfaz al Banco de
la Nación.
Si ya existe una no conformidad similar, indique aquí su Medida correctiva Nro.:
Ref. NC-2019-02 (mismo proceso de planillas, nuevo vector operacional).
¿Es necesario tomar medidas correctivas? SÍ - NO (marcar con un círculo)
( X ) SÍ ( ) NO
Medida correctiva a implementar:
Establecer trámite digital en Sisgedo con token Reniec y generación de hash SHA-256 para validación
por el tesorero antes de la dispersión de fondos.
¿Quién debe estar informado sobre la medida implementada?:
Subdirección de Personal, Dirección General de Administración y Tesorería.
Aprobado por:
Fecha límite para la implementa
Persona responsable
ción:
de la implementa
Dr. Hugo José Sánchez (Rector)
ción:
2025-09-30
Lic. Martha Elena Cór
dova (Subdirectora de
Personal)
Medida correctiva implementada el: 2025-09-18 Firma:
Firma registrada en
PIMS
Efectividad de la medida implementada revisada el: 2025-10-20
Firma:
Validación de planillas de setiembre y octubre ejecutadas al 100% median
Firma registrada en
te protocolo de doble firma y hash conforme. Estado: CERRADA.
PIMS
Si es necesario realizar cambios al documento, especifíquelos aquí: Firma:
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Modificación de instructivo de interfaz bancaria en GB4-PRC-DOC-01. Firma registrada en
PIMS
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Medida correctiva nro. CAPA-2025-03 AMARILLO
Descripción de la no-conformidad:
Tres operadores de admisión y planillas en filiales ingresaron credenciales en ejercicio simulado de
spear-phishing.
No-conformidad identificada en:
Nombre de la persona que identi
Firma:
ficó la no-conformidad:
Prueba Controlada de Conciencia
Firma registrada en
ción SGPI (Cláusula 7.3 y Control
PIMS
Ing. Carlos M. Benítez (OSI / DPO)
A.3.17)
Causa de la no-conformidad:
Falta de familiarización con vectores de suplantación dirigidos y ausencia de capacitación presencial
en filiales.
Si ya existe una no conformidad similar, indique aquí su Medida correctiva Nro.:
No registra antecedente en personal de filiales regionales.
¿Es necesario tomar medidas correctivas? SÍ - NO (marcar con un círculo)
( X ) SÍ ( ) NO
Medida correctiva a implementar:
Ejecutar taller híbrido de reforzamiento anti-phishing (GB4-CAP-INC-01) y exigir aprobación con
nota mínima de 14/20.
¿Quién debe estar informado sobre la medida implementada?:
Coordinadores de Filial Camaná y Majes, Dirección de Admisión y DUTIC.
Aprobado por:
Fecha límite para la implementa
Persona responsable
ción:
de la implementa
Dr. Hugo José Sánchez (Rector)
ción:
2025-12-15
Ing. Carlos M. Benítez
(Oficial de Seguridad /
DPO)
Medida correctiva implementada el: 2025-11-07 Firma:
Firma registrada en
PIMS
Efectividad de la medida implementada revisada el: 2025-12-15
Firma:
Taller impartido del 3 al 7 de noviembre de 2025; simulación de re-
Firma registrada en
-evaluación programada para la primera semana de diciembre. Estado:
PIMS
EN_SEGUIMIENTO.
UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA Confidencial
Si es necesario realizar cambios al documento, especifíquelos aquí:
Firma:
Actualización del calendario de concienciación en GB4-CAP-INC-01.
Firma registrada en
PIMS