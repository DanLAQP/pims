---
archivo: 7_Salidas_del_agente_Remedia/plan-acciones-correctivas_AUD-2026-004_UNSA.md
titulo: Plan de acciones correctivas PIMS
uso: Plan de acciones correctivas generado por Remedia (cl. 10.2 a–c) para AUD-2026-004.
---

# Plan de acciones correctivas PIMS
## ISO/IEC 27701 (cl. 10 / 27001 cl. 10.2) y Ley N.° 29733

| Campo | Valor |
|---|---|
| Organización | Universidad Nacional de San Agustín de Arequipa – UNSA (caso sintético GB6) |
| Informe de origen | Auditoría interna AUD-2026-004 – GB3-INF-AUD-01 v10.0 (UNSA, sintético) |
| Fecha de inicio del plan | 2026-12-08 |
| Brechas recibidas | NC: 5 · P: 3 · SE: 0 |
| Planes generados | 8 (contención inmediata en 8) |
| Procedimiento interno | GB6-PRC-NC-01 (8 pasos; semáforo RAG y escalamiento a Rectorado) |
| Presupuesto total | S/ 285,600 |
| Semáforo RAG | ROJO 0 · ÁMBAR 8 · VERDE 0 |
| Generado por | Remedia (agente de acciones correctivas) |

> Este plan es una propuesta técnica orientativa y no constituye asesoría legal vinculante.

## 1. Resumen
- Planes por horizonte: 0–3 meses 5 · 3–6 meses 3 · 6–12 meses 0
- Causas raíz más frecuentes: Tecnología (4), Gobierno (3), Procedimiento (1)
- Plan de acciones correctivas consolidado para el SGPI v3.0 multisede de la UNSA (Ciclo #1, auditoría AUD-2026-004). Se han formulado 8 planes (CAPA-26-004-R01 a CAPA-26-004-R08) para cubrir el 100% de las brechas NC y P. Causa raíz predominante: fallas de Gobierno y Tecnología por falta de supervisión descentralizada en filiales y controles informáticos nominativos. Dependencia crítica: CAPA-26-004-R01 (Plan de cierre semanal con reporte a Rectorado). Presupuesto total asignado: S/ 285,600. Reincidencias tratadas: CAPA-25-001-02 (Camaná/MDM) y CAPA-2022-002-04 (Tesorería). Este plan es una propuesta técnica orientativa y no constituye asesoría legal vinculante.

## 2. Contención inmediata (≤ 7 días)
| Plan | Brecha | Acción de contención | Responsable | Fecha límite | Ejecutada |
|---|---|---|---|---|---|
| CAPA-26-004-R01 | H-08 | Emisión de Resolución Rectoral de priorización y congelamiento de plazos administrativos para atención inmediata de las 20 CAPAs vencidas. | Órgano de Control Institucional | 2026-12-15 | — |
| CAPA-26-004-R02 | H-01 | Bloqueo temporal de descargas de padrones de postulantes en formato no cifrado en los servidores de la Filial Camaná. | Oficina de Tecnologías de Información | 2026-12-13 | — |
| CAPA-26-004-R03 | H-02 | Cambio inmediato de contraseñas de las cuentas TES-GEN-01/02 con supervisión presencial diaria de las operaciones de caja. | Oficina de Tesorería | 2026-12-11 | 2026-12-08 |
| CAPA-26-004-R04 | H-04 | Deshabilitar temporalmente el perfil de auto-aprobación de actas en el módulo de notas, requiriendo validación por el Director de Departamento Académico. | Oficina de Tecnologías de Información | 2026-12-13 | — |
| CAPA-26-004-R05 | H-06 | Revocación temporal inmediata de los accesos VPN a las 12 cuentas externas hasta su enrolamiento en MFA. | Oficina de Tecnologías de Información | 2026-12-11 | — |
| CAPA-26-004-R06 | H-03 | Establecer un flujo manual provisorio atendido por la mesa de partes digital para solicitudes de portabilidad mientras concluye el software. | Oficina de Tecnologías de Información | 2026-12-15 | — |
| CAPA-26-004-R07 | H-05 | Verificación manual y cifrado directo por BitLocker local en las laptops de filiales que almacenan o procesan datos personales sensibles. | Filial Camaná | 2026-12-15 | — |
| CAPA-26-004-R08 | H-07 | Restringir los permisos de lectura a la carpeta física de blobs escaneados exclusivamente al servidor de aplicaciones de Tesorería. | Oficina de Tesorería | 2026-12-15 | — |

## 3. Planes de acción
### CAPA-26-004-R01 – Plan de cierre semanal de CAPAs vencidas y evaluación de eficacia 2024–2025
| Campo | Detalle |
|---|---|
| Brechas / controles | H-08 · G1, G2 |
| Riesgo | Alto |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-17 y CAPA-26-004-18 en la bitácora GB6. Se constató que los cierres de CAPAs 2024-2025 no incluyeron métrica de eficacia, permitiendo la reaparición de hallazgos en Tesorería y Filiales. |
| Reincidencia de | No |
| Causa raíz | Gobierno: El gobierno del SGPI carecía de un procedimiento formal de seguimiento semanal con reporte a la alta dirección y escalamiento rectoral ante demoras en el cierre de CAPAs. |
| Porqués | 1. ¿Por qué vencieron 20 CAPAs sin cierre? Porque las áreas operativas postergaron la ejecución de las acciones comprometidas. 2. ¿Por qué las áreas postergaron la ejecución? Porque no existía un mecanismo de seguimiento continuo ni supervisión semanal de los compromisos. 3. ¿Por qué no había seguimiento continuo? Porque las revisiones del SGPI se realizaban únicamente de forma semestral en auditorías. 4. ¿Por me no se alertó el retraso? Porque el tablero de control GB8 no enviaba alertas de escalamiento automático a Rectorado. 5. ¿Por qué no había alertas de escalamiento? Porque el procedimiento GB6-PRC-NC-01 no formalizaba el reporte semanal a Rectorado para el semáforo ROJO. |
| Contención | Emisión de Resolución Rectoral de priorización y congelamiento de plazos administrativos para atención inmediata de las 20 CAPAs vencidas. |
| Acciones | Presentar a Rectorado el plan de cierre consolidado de las 20 CAPAs vencidas con hitos semanales de avance hasta febrero de 2027. – Órgano de Control Institucional – 2027-01-07 – S/ 4,800 (Abierta)<br>Ejecutar la medición de eficacia de las CAPAs cerradas en el periodo 2024–2025 mediante muestreo dirigido con verificación de reincidencia. – OSI / DPO – 2027-02-06 – S/ 6,900 (Abierta) |
| Evidencia de cierre | Plan de cierre semanal GB6-PLN-CIE-01 aprobado por Rectorado e informe de estado semanal.<br>Informe de verificación de eficacia GB6-INF-EFI-01 firmado por el Oficial de Datos / OSI. |
| Verificación de eficacia | Indicador: Porcentaje de CAPAs vencidas cerradas y porcentaje de CAPAs 2024-2025 con eficacia verificada. · Meta: 100% de CAPAs vencidas cerradas y 100% de muestras verificadas sin reincidencia. · Método: Revisión semanal del tablero GB8-KPI-TAB-01 y auditoría de muestra documental en bitácora GB6-REG-CAPA-01. · Fecha: 30 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 5.2, 5.3, 6.2.1.1; 6.3.1.1 · Ley 29733 Art. 9, 28; Regl. (oficial de datos personales) |
| Depende de | Ninguna |
| Presupuesto (paso 4) | S/ 11,700 |
| Cambios al SGPI (paso 8) | Procedimiento GB6-PRC-NC-01, Tablero de Control GB8-KPI-TAB-01, Plan de Tratamiento de Riesgos GB1-PTR-01. |

### CAPA-26-004-R02 – Tratamiento del riesgo del padrón de Camaná, renovación del SOC multisede y programa de auditoría 2027
| Campo | Detalle |
|---|---|
| Brechas / controles | H-01 · G7, S4 |
| Riesgo | Alto |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-01, CAPA-26-004-02 e incidente INC-033/INC-013. Se identifica reincidencia respecto a la CAPA-25-001-02 por tratamiento incompleto de los riesgos de la Filial Camaná. |
| Reincidencia de | CAPA-25-001-02 |
| Causa raíz | Gobierno: Ausencia de coordinación técnica entre la OTI y las filiales para la actualización oportuna de la matriz de riesgos multisede y la contratación centralizada de servicios SOC. |
| Porqués | 1. ¿Por qué el riesgo RSK-2026-CAM-03 sigue sin tratamiento? Porque la OTI no actualizó la matriz de riesgos al integrar la Filial Camaná. 2. ¿Por qué no se actualizó la matriz de riesgos? Porque no se contemplaron las amenazas de fuga de datos en el traslado de padrones descentralizados. 3. ¿Por qué se repitió el incidente de exposición INC-013? Porque el monitoreo de eventos SOC para las filiales no estaba operando de manera continua. 4. ¿Por qué venció el servicio del SOC? Porque el trámite administrativo de renovación no se inició con la debida anticipación. 5. ¿Por qué no se anticipó la renovación? Porque el programa de supervisión del SGPI no evaluaba el ciclo de vida de los contratos de terceros de alcance multisede. |
| Contención | Bloqueo temporal de descargas de padrones de postulantes en formato no cifrado en los servidores de la Filial Camaná. |
| Acciones | Vincular el plan de tratamiento de riesgos del SGPI al riesgo RSK-2026-CAM-03 sobre el padrón de postulantes de la Filial Camaná, incorporando controles de cifrado y restricción de descarga. – Oficina de Tecnologías de Información – 2027-01-07 – S/ 5,400 (Abierta)<br>Gestionar y suscribir la renovación de la adenda del convenio SOC para el servicio de monitoreo de seguridad 24/7 con alcance multisede (Arequipa, Camaná y Majes). – Oficina de Tecnologías de Información – 2027-01-22 – S/ 96,000 (Abierta)<br>Actualizar el programa anual de auditoría interna 2027 integrando el enfoque multisede para la recertificación bajo la norma ISO/IEC 27701:2025. – OSI / DPO – 2027-02-06 – S/ 4,200 (Abierta) |
| Evidencia de cierre | Ficha de riesgo RSK-2026-CAM-03 actualizada y aprobada en la Matriz de Riesgos GB4-REG-RSK-01.<br>Contrato de servicio SOC suscrito y acta de conformidad de inicio de monitoreo 24/7 en las 3 sedes.<br>Programa de Auditoría Interna 2027 GB3-PRG-AUD-01 aprobado por el Comité de Privacidad. |
| Verificación de eficacia | Indicador: Porcentaje de riesgos de filiales con plan de tratamiento enlazado y nivel de cobertura del monitoreo SOC multisede. · Meta: 100% de riesgos tratados y 100% de eventos de seguridad de las 3 sedes monitoreados 24/7 por el SOC. · Método: Verificación en la matriz de riesgos GB4 y reportes mensuales de eventos incidentales generados por el SOC. · Fecha: 45 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 A.7.2.5; 6.8, 6.9.3.1, 6.9.4.1 · Ley 29733 Regl. (evaluación de impacto); Art. 16 |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 105,600 |
| Cambios al SGPI (paso 8) | Matriz de Riesgos GB4-REG-RSK-01, Programa de Auditoría GB3-PRG-AUD-01, Declaración de Aplicabilidad GB2-SOA-01. |

### CAPA-26-004-R03 – Eliminación de cuentas genéricas en Tesorería, bitácora de cesiones D.S. 016-2024-JUS y lecciones aprendidas
| Campo | Detalle |
|---|---|
| Brechas / controles | H-02 · R3, S1 |
| Riesgo | Alto |
| Estado | En curso |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-2022-002-04 y CAPA-26-004-06. Se confirmó reincidencia directa del hallazgo del 2022 debido a que el cierre anterior no verificó la eliminación técnica de usuarios en el Directorio Activo. |
| Reincidencia de | CAPA-2022-002-04 |
| Causa raíz | Tecnología: La acción remediadora previa (CAPA-2022-002-04) confió en una medida administrativa (circular) sin realizar la reingeniería técnica de perfiles en el aplicativo legacy ni revocar el acceso técnico. |
| Porqués | 1. ¿Por qué persisten las cuentas TES-GEN-01/02? Porque los cajeros de Tesorería continúan iniciando sesión con credenciales compartidas. 2. ¿Por qué comparten credenciales? Porque el aplicativo legacy no contaba con licencias ni módulos de autenticación individual por turno. 3. ¿Por qué no se modificó el aplicativo en 2022? Porque la CAPA-2022-002-04 solo contempló una circular prohibitiva emitida por Administración. 4. ¿Por qué no se verificó el cumplimiento técnico? Porque no se incluyó una prueba de penetración ni auditoría de directorio al verificar la eficacia. 5. ¿Por qué falló el gobierno del control? Porque la OTI y Tesorería no coordinaron el desarrollo informático requerido para la trazabilidad nominativa y cesión de datos. |
| Contención | Cambio inmediato de contraseñas de las cuentas TES-GEN-01/02 con supervisión presencial diaria de las operaciones de caja. |
| Acciones | Deshabilitar y eliminar del Active Directory y del aplicativo legacy las cuentas genéricas TES-GEN-01/02, creando cuentas nominativas e individuales para los cajeros de Tesorería. – Oficina de Tesorería – 2027-01-07 – S/ 7,200 (Cerrada)<br>Desarrollar e implementar el módulo automatizado de registro y bitácora de cesiones de datos personales en el aplicativo de Tesorería conforme al Reglamento D.S. 016-2024-JUS. – Oficina de Tecnologías de Información – 2027-02-06 – S/ 18,500 (Abierta)<br>Redactar y publicar el informe de lecciones aprendidas sobre eliminación de cuentas compartidas e identificación nominativa para el expediente de recertificación 2026. – OSI / DPO – 2027-02-21 – S/ 3,600 (Abierta) |
| Evidencia de cierre | Acta OTI-TES-2026-12-01: cuentas TES-GEN-01 y TES-GEN-02 deshabilitadas en el AD y en el sistema de Tesorería; 6 cuentas nominativas creadas con MFA. Adjunta captura de la consola y lista de usuarios.<br>Manual de usuario, código desplegado y reporte de auditoría del log automatizado de cesiones.<br>Informe de lecciones aprendidas GB6-INF-LEC-01 aprobado por el Oficial de Datos / OSI. |
| Verificación de eficacia | Indicador: Número de cuentas genéricas activas en Tesorería y porcentaje de cesiones registradas automáticamente. · Meta: 0 cuentas genéricas activas y 100% de cesiones registradas en la bitácora automatizada conforme al D.S. 016-2024-JUS. · Método: Auditoría del directorio activo e inspección del registro de auditoría de transacciones del sistema de Tesorería. · Fecha: 45 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 6.6.1.2, 6.6.2.1, 6.6.2.2; A.7.5.3, A.7.5.4 · Ley 29733 Art. 9, 16; Art. 18; Regl. |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 29,300 |
| Cambios al SGPI (paso 8) | Política de Control de Acceso GB2-POL-ACC-01, Manual del Sistema de Tesorería, Registro de Actividades de Tratamiento GB2-RAT-01. |
| Último dictamen | Se ha aceptado la evidencia presentada para la Acción 6, que queda cerrada. El plan pasa a estado 'En curso' al mantener abiertas las acciones 7 y 8. |

### CAPA-26-004-R04 – Alimentación del tablero GB8 para filiales y segregación de funciones en el módulo de notas
| Campo | Detalle |
|---|---|
| Brechas / controles | H-04 · G1, S1 |
| Riesgo | Alto |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-09 y CAPA-26-004-10 de la bitácora 2026. Se identificó la discontinuidad en el flujo de indicadores hacia GB8 acumulada desde julio de 2026. |
| Reincidencia de | No |
| Causa raíz | Tecnología: Inexistencia de controles automatizados de segregación de funciones (SoD) en el desarrollo de software académico y desatención en el mantenimiento de las canalizaciones de datos (ETL) de filiales. |
| Porqués | 1. ¿Por qué no alimentaban los indicadores de filiales al tablero GB8? Porque las tareas programadas de extracción de datos en los servidores de filiales fallaron en julio y no fueron monitoreadas. 2. ¿Por qué no se monitorearon las tareas programadas? Porque no había un responsable de monitoreo de telemetría de filiales asignado en OTI. 3. ¿Por qué un docente puede aprobar sus propias actas? Porque la regla de negocio del sistema académico no implementó la validación cruzada de firmas. 4. ¿Por qué no se implementó la validación cruzada? Porque los requerimientos de seguridad e ISO 27701 no fueron incluidos en la especificación del módulo informático. 5. ¿Por qué faltaron requerimientos de seguridad? Porque el proceso de ciclo de desarrollo de software en OTI no requiere la aprobación previa de Privacidad por Diseño. |
| Contención | Deshabilitar temporalmente el perfil de auto-aprobación de actas en el módulo de notas, requiriendo validación por el Director de Departamento Académico. |
| Acciones | Reconfigurar y automatizar los scripts de sincronización API para alimentaciones periódicas de métricas de privacidad de las filiales Camaná y Majes al tablero GB8-KPI-TAB-01. – Oficina de Tecnologías de Información – 2027-01-22 – S/ 14,200 (Abierta)<br>Modificar la matriz de permisos y roles del módulo de notas académicas impidiendo que un docente apruebe o cierre sus propias actas de evaluación (segregación de funciones SoD). – Oficina de Tecnologías de Información – 2027-02-06 – S/ 12,800 (Abierta) |
| Evidencia de cierre | Tablero GB8-KPI-TAB-01 actualizado con datos en línea de Arequipa, Camaná y Majes y reporte de ejecución de scripts.<br>Matriz de roles actualizada, informe de pruebas de control de acceso SoD y pase a producción del módulo de notas. |
| Verificación de eficacia | Indicador: Porcentaje de indicadores de filiales reportados en el tablero GB8 y número de conflictos SoD detectados en el módulo de notas. · Meta: 100% de indicadores de filiales alimentados mensualmente y 0 conflictos SoD en la aprobación de actas. · Método: Verificación directa del tablero GB8-KPI-TAB-01 y auditoría de matriz de privilegios en la base de datos del sistema académico. · Fecha: 60 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 6.6.1.2, 6.6.2.1, 6.6.2.2; 5.2, 5.3, 6.2.1.1 · Ley 29733 Art. 9, 16; Art. 9, 28 |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 27,000 |
| Cambios al SGPI (paso 8) | Matriz de Control de Acceso GB2-MAT-ACC-01, Tablero de Indicadores GB8-KPI-TAB-01, Procedimiento de Gestión de Cambios OTI-PRC-CHG-01. |

### CAPA-26-004-R05 – Enrolamiento MFA para VPN de docentes externos y capacitación en ISO/IEC 27701:2025
| Campo | Detalle |
|---|---|
| Brechas / controles | H-06 · G5, S1 |
| Riesgo | Alto |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-13 y CAPA-26-004-14 en la bitácora GB6. La excepción de otorgamiento VPN a docentes internacionales no contempló enrolamiento remoto guiado. |
| Reincidencia de | No |
| Causa raíz | Procedimiento: Inexistencia de una política de control de accesos externos que exija MFA obligatorio antes de habilitar túneles VPN internacionales y falta de capacitación del personal auditor en la norma 2025. |
| Porqués | 1. ¿Por qué 12 docentes externos accedían sin MFA? Porque fueron dados de alta mediante una excepción temporal sin aplicar la directiva de MFA. 2. ¿Por qué no se aplicó la directiva de MFA? Porque la directiva solo estaba implementada para el personal administrativo interno de la sede central. 3. ¿Por qué no se incluyó a posgrado? Porque la coordinación de Posgrado gestionó las cuentas directamente con soporte OTI sin pasar por la validación del SGPI. 4. ¿Por qué OTI concedió el acceso sin validar SGPI? Porque no existía un flujo automatizado de mesa de ayuda que condicione la creación de VPN al enrolamiento MFA. 5. ¿Por me la auditoría interna no detectó la brecha antes? Porque el equipo de auditores no había recibido la capacitación sobre los nuevos controles ISO/IEC 27701:2025. |
| Contención | Revocación temporal inmediata de los accesos VPN a las 12 cuentas externas hasta su enrolamiento en MFA. |
| Acciones | Enrolar obligatoriamente en la plataforma MFA a los 12 docentes externos de posgrado que acceden por VPN y revocar cualquier acceso remoto no conforme. – Oficina de Tecnologías de Información – 2027-01-07 – S/ 6,400 (Abierta)<br>Impartir el taller de capacitación y actualización en la norma ISO/IEC 27701:2025 dirigido a 30 auditores internos del SGPI de la UNSA. – OSI / DPO – 2027-02-06 – S/ 15,000 (Abierta) |
| Evidencia de cierre | Reporte de autenticación de la plataforma VPN/MFA confirmando el enrolamiento del 100% de los docentes externos.<br>Acta de capacitación, lista de asistencia firmada y certificados del taller de ISO/IEC 27701:2025. |
| Verificación de eficacia | Indicador: Porcentaje de cuentas VPN externas con MFA habilitado y porcentaje de auditores internos capacitados en ISO/IEC 27701:2025. · Meta: 100% de cuentas VPN con MFA y 30 auditores internos capacitados y evaluados. · Método: Auditoría de logs de autenticación VPN y evaluación de conocimientos post-taller. · Fecha: 45 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 6.6.1.2, 6.6.2.1, 6.6.2.2; 6.4.2.2 · Ley 29733 Art. 9, 16 |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 21,400 |
| Cambios al SGPI (paso 8) | Procedimiento de Conexión Remota VPN GB2-PRC-VPN-01, Plan de Capacitación SGPI GB3-PLN-CAP-01. |

### CAPA-26-004-R06 – Módulo de portabilidad de datos en el portal ARCO-P y capacitación CAS Filial Majes
| Campo | Detalle |
|---|---|
| Brechas / controles | H-03 · D1 |
| Riesgo | Medio |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-07 y AUD-2025-001/H-03. Se evidenció postergación sistemática de la tarea P-118 en el backlog del portal web. |
| Reincidencia de | No |
| Causa raíz | Tecnología: Falta de priorización en el desarrollo del módulo de portabilidad de datos en formato interoperable estructurado y falta de inductivo en ARCO para personal nuevo CAS de filiales. |
| Porqués | 1. ¿Por qué el portal ARCO-P solo atendía 4 de 5 derechos? Porque el desarrollo de la portabilidad se dejó pendiente en el backlog P-118. 2. ¿Por qué se dejó pendiente la portabilidad? Porque OTI priorizó la atención de solicitudes de rectificación y cancelación al considerarlas más frecuentes. 3. ¿Por qué no se definieron las especificaciones de la portabilidad? Porque no se contaba con un estándar de formato interoperable (JSON/XML) aprobado por la UNSA. 4. ¿Por qué el personal de Majes no guiaba a los usuarios sobre portabilidad? Porque no habían recibido la inducción en el procedimiento ARCO al ingresar por contrato CAS. 5. ¿Por qué no recibieron la inducción? Porque el plan de capacitación del SGPI no estaba sincronizado con las contrataciones de Recursos Humanos de las filiales. |
| Contención | Establecer un flujo manual provisorio atendido por la mesa de partes digital para solicitudes de portabilidad mientras concluye el software. |
| Acciones | Desarrollar y desplegar el módulo de descarga interoperable estructurada (JSON/XML) para el derecho de portabilidad en el portal ARCO-P web (resolviendo la tarea P-118). – Oficina de Tecnologías de Información – 2027-03-08 – S/ 16,500 (Abierta)<br>Dictar el taller de capacitación en atención de derechos ARCO y gestión de privacidad para las 52 personas del personal CAS nuevo de la Filial Majes. – OSI / DPO – 2027-04-07 – S/ 8,200 (Abierta) |
| Evidencia de cierre | Portal ARCO-P v2.4 en producción con opción de descarga de portabilidad activa e informe de pruebas funcionales.<br>Registro de asistencia, material didáctico y evaluaciones aprobadas del personal CAS de la Filial Majes. |
| Verificación de eficacia | Indicador: Porcentaje de derechos ARCO soportados en la plataforma web (meta 5/5) y porcentaje de personal CAS de Majes capacitado. · Meta: 100% de los 5 derechos ARCO disponibles en línea y 100% de los 52 colaboradores CAS capacitados. · Método: Pruebas de solicitud de portabilidad de datos en el portal ARCO-P y registro de notas de la inducción CAS. · Fecha: 60 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9 · Ley 29733 Art. 19–22, 24; Regl. |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 24,700 |
| Cambios al SGPI (paso 8) | Procedimiento de Atención de Derechos ARCO GB2-PRC-ARC-01, Manual del Portal ARCO-P. |

### CAPA-26-004-R07 – Reactivación de la mejora continua CI-2024-11 (MDM/BitLocker en filiales) e informe de seguimiento multisede
| Campo | Detalle |
|---|---|
| Brechas / controles | H-05 · S2 |
| Riesgo | Medio |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-11, CAPA-26-004-12 y CAPA-25-001-02. Se constató la paralización de la mejora continua CI-2024-11 por falta de renovación de licencias desde junio de 2026. |
| Reincidencia de | CAPA-25-001-02 |
| Causa raíz | Gobierno: Desatención en la renovación del licenciamiento de la plataforma MDM y falta de control administrativo central sobre los activos tecnológicos asignados a las sedes de Camaná y Majes. |
| Porqués | 1. ¿Por qué se paralizó la mejora CI-2024-11? Porque las licencias del software MDM expiraron en junio de 2026. 2. ¿Por qué expiraron sin renovación? Porque la Filial Camaná no contaba con una partida de renovación recurrente en su presupuesto anual. 3. ¿Por qué no se centralizó la partida en OTI? Porque los activos de las filiales se registraron como gasto independiente sin mantenimiento de licencias. 4. ¿Por qué no se detectó la falta de cifrado a tiempo? Porque el tablero de seguimiento no consolidaba el estado de protección de endpoints de filiales. 5. ¿Por qué el tablero no consolidaba endpoints? Porque la gestión de la mejora continua no contaba con enlaces de cumplimiento coordinados por la OSI. |
| Contención | Verificación manual y cifrado directo por BitLocker local en las laptops de filiales que almacenan o procesan datos personales sensibles. |
| Acciones | Renovar las licencias de la plataforma MDM e implementar el enrolamiento con cifrado BitLocker en las 120 laptops asignadas a las filiales de Camaná y Majes. – Filial Camaná – 2027-03-08 – S/ 31,200 (Abierta)<br>Elaborar y publicar el reporte consolidado de seguimiento multisede del SGPI con semáforo RAG por sede y por control ISO 27701. – OSI / DPO – 2027-04-07 – S/ 4,500 (Abierta) |
| Evidencia de cierre | Consola MDM con reporte de 120 laptops administradas, cifradas con BitLocker y con directivas de seguridad activas.<br>Informe de seguimiento multisede GB8-INF-SGM-01 publicado en el portal interno de la UNSA. |
| Verificación de eficacia | Indicador: Porcentaje de laptops de filiales gestionadas mediante MDM con cifrado activo y emisión periódica del reporte multisede. · Meta: 100% de las 120 laptops cifradas y administradas centralmente por MDM. · Método: Auditoría remota de la consola MDM e inspección de reportes de cumplimiento por sede. · Fecha: 60 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 6.7.1.1, A.7.4.9 · Ley 29733 Art. 16 |
| Depende de | CAPA-26-004-R01 |
| Presupuesto (paso 4) | S/ 35,700 |
| Cambios al SGPI (paso 8) | Plan de Mejora Continua GB5-PLN-MJC-01, Registro de Equipos Móviles GB2-REG-EQP-01. |

### CAPA-26-004-R08 – Cifrado de blobs de vouchers en Tesorería e integración del repositorio documental multisede
| Campo | Detalle |
|---|---|
| Brechas / controles | H-07 · S2 |
| Riesgo | Medio |
| Estado | Abierta |
| Semáforo RAG | ÁMBAR – En curso dentro del plazo |
| NC similares (paso 3) | Revisadas CAPA-26-004-15 y CAPA-26-004-16. Se identificó el alcance parcial de la fase de cifrado 2024 en la base de datos legacy de Tesorería. |
| Reincidencia de | No |
| Causa raíz | Tecnología: La fase inicial de cifrado de la base de datos de Tesorería (2024) omitió los campos de almacenamiento binario (blobs) por limitaciones de rendimiento sin programar una segunda etapa técnica. |
| Porqués | 1. ¿Por qué no se cifraron los blobs de vouchers escaneados? Porque el script de cifrado ejecutado en 2024 solo abarcó campos alfanuméricos e índices. 2. ¿Por qué no se abarcó el volumen binario? Porque la herramienta utilizada generaba alta latencia al procesar archivos adjuntos de gran tamaño. 3. ¿Por qué no se adquirió un módulo especializado de cifrado de blobs? Porque el proyecto se dio por concluido preliminarmente tras cifrar los índices. 4. ¿Por qué se dio por concluido? Porque la verificación de cierre no exigió una prueba de inspección de datos binarios en disco. 5. ¿Por qué falló la verificación de cierre? Porque el procedimiento SGPI de validación criptográfica no contemplaba un checklist específico para objetos BLOB. |
| Contención | Restringir los permisos de lectura a la carpeta física de blobs escaneados exclusivamente al servidor de aplicaciones de Tesorería. |
| Acciones | Implementar la extensión de la solución de cifrado AES-256 para los archivos adjuntos binarios (blobs de 1,1 GB) de vouchers escaneados en la base de datos legacy de Tesorería. – Oficina de Tesorería – 2027-03-08 – S/ 23,400 (Abierta)<br>Desplegar el repositorio documental digital seguro e integrar las evidencias de cumplimiento de las filiales de Camaná y Majes con firma digital del enlace respectivo. – OSI / DPO – 2027-04-07 – S/ 6,800 (Abierta) |
| Evidencia de cierre | Reporte técnico de verificación de cifrado de blobs en almacenamiento de Tesorería y acta de pruebas de recuperabilidad.<br>Repositorio de evidencias activo con estructura multisede e informes de auditoría firmados digitalmente. |
| Verificación de eficacia | Indicador: Porcentaje de volumen de blobs de vouchers escaneados cifrados y nivel de integración del repositorio documental de filiales. · Meta: 100% de los 1,1 GB de blobs cifrados en reposo y 100% de filiales integradas al repositorio seguro. · Método: Inspección criptográfica de los archivos almacenados en el servidor de Tesorería e inspección del repositorio digital multisede. · Fecha: 60 días después del cierre |
| Estado esperado del control | C |
| Referencias | ISO/IEC 27701 6.7.1.1, A.7.4.9 · Ley 29733 Art. 16 |
| Depende de | CAPA-26-004-R03 |
| Presupuesto (paso 4) | S/ 30,200 |
| Cambios al SGPI (paso 8) | Política de Cifrado y Criptografía GB2-POL-CRY-01, Manual de Arquitectura de Datos de Tesorería. |

## 4. Acciones de verificación (controles SE)
| Brechas | Evidencia a recopilar | Responsable | Fecha | Estado |
|---|---|---|---|---|

## 5. Tablero de seguimiento
| Indicador | Valor actual | Meta |
|---|---|---|
| Avance del plan | 0 % | 100 % al vencer el último plazo |
| Eficacia | — | ≥ 90 % |
| Vencidas | 0 | 0 |
| Contención a tiempo | 12 % | 100 % |
| Reincidencia | 3 (CAPA-26-004-R02 ← CAPA-25-001-02, CAPA-26-004-R03 ← CAPA-2022-002-04, CAPA-26-004-R07 ← CAPA-25-001-02) | 0 |
| Semáforo ROJO | 0 | 0 |
| Escaladas a Rectorado | 0 · pendientes de escalar: 0 | Todo ROJO escalado |
| Presupuesto comprometido | S/ 285,600 | — |

## 6. Limitaciones y supuestos
- Las causas raíz fueron planteadas por un agente de IA a partir del informe; confirmarlas es la primera acción de cada plan.
- Los dictámenes de cierre y eficacia del agente verificador dependen de la evidencia registrada por los responsables y deben ser revisados por el oficial de datos personales.
- Los plazos legales deben verificarse en el Reglamento D.S. 016-2024-JUS vigente.
