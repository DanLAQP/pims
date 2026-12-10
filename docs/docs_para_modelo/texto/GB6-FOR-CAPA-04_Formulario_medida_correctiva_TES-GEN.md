---
archivo: 4_Registros_sinteticos_UNSA_llenados/GB6-FOR-CAPA-04_Formulario_medida_correctiva_TES-GEN.docx
titulo: Formulario de Medida Correctiva — CAPA-26-004-04
uso: Formulario de medida correctiva llenado (8 pasos) de la reincidencia TES-GEN.
---

UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA
Formulario de Medida Correctiva — CAPA-26-004-04
Código | GB6-FOR-CAPA-04
Versión | 1.0
Fecha de la versión | 2026-11-14
Creado por | Ing. Aldo Gutiérrez Ramos — Lead Macro Grupo B GB6 (Acciones Correctivas)
Revisado por | C.P.C. Jorge Apaza Huamán — Auditor Interno Líder
Aprobado por | Ing. Carlos M. Benítez — Oficial de Seguridad de la Información (OSI / DPO)
Nivel de confidencialidad | Confidencial
Naturaleza de los datos | Información sintética con fines académicos (caso UNSA, Macro Grupo B)
1. Identificación de la no conformidad
Campo | Registro
Origen | Auditoría interna AUD-2026-004, hallazgo H-02 (No conformidad mayor)
Requisito incumplido | ISO/IEC 27701:2025 cl. 7.4 y control de acceso; Ley 29733 art. 9 y 16; D.S. 016-2024-JUS (medidas de seguridad)
Descripción | Persisten las cuentas genéricas TES-GEN-01/02 de Tesorería pese al compromiso CAPA-2022-002-04 (reincidencia desde 2022).
Evidencia objetiva | Usuarios TES-GEN-01/02 activos en el directorio (captura 2026-10-22); 1 140 operaciones de caja registradas con esas cuentas en octubre de 2026
Proceso / área | Caja y Tesorería — Sede central Arequipa
Detectada por / fecha | Ing. Miguel Ángel Paredes Núñez (auditor) — 2026-10-22
¿Ya existía? | Sí. Reincidencia de CAPA-2022-002-04 (cerrada en 2022 con una circular)
2. Corrección inmediata (contención)
Acción de contención | Responsable | Fecha | Estado
Cambiar contraseñas de TES-GEN-01/02 y restringirlas al horario de caja | OTI — Ing. L. Luque | 2026-10-23 | Ejecutada
Activar registro de auditoría por estación para identificar al operador | OTI — Ing. C. Zárate | 2026-10-27 | Ejecutada
3. Análisis de causa raíz (5 porqués)
¿Por qué persisten TES-GEN-01/02? Porque los cajeros siguen usándolas por turnos.
¿Por qué las usan? Porque el sistema legacy de caja no admite sesiones nominales simultáneas por ventanilla.
¿Por qué no se cambió el sistema? Porque la CAPA-2022-002-04 se cerró con una circular y no con un cambio técnico.
¿Por qué se cerró así? Porque el cierre no exigió medir la eficacia (reincidencia) antes de declararla cerrada.
¿Por qué no se exigió? Porque el procedimiento de 2022 no tenía el paso de verificación de eficacia por el OSI.
Causa raíz (Tecnología): El sistema de caja legacy obliga a compartir cuentas y la CAPA anterior se cerró sin verificar eficacia.
4. Acciones correctivas
# | Acción | Responsable | Plazo | Evidencia de cierre
1 | Habilitar sesiones nominales por ventanilla en el sistema de caja (parche del proveedor) | CPC. Víctor Hugo Chávez Aguilar | 2027-01-15 | Acta de pase a producción y captura de configuración
2 | Dar de baja definitiva TES-GEN-01/02 en el directorio | Ing. Luis Guillermo Luque Condori | 2027-01-20 | Reporte del directorio sin cuentas genéricas
3 | Incluir en GB6-PRC-NC-01 la verificación de eficacia obligatoria antes del cierre | Ing. Aldo Gutiérrez Ramos — Lead Macro Grupo B GB6 (Acciones Correctivas) | 2026-12-20 | GB6-PRC-NC-01 v4.0 aprobado
5. Verificación de eficacia
Indicador | Meta | Método | Fecha de verificación
Cuentas genéricas activas en Tesorería | 0 durante 90 días | Extracción mensual del directorio y logs de caja por operador nominal | 2027-04-20
6. Seguimiento RAG y escalamiento
Fecha | Avance | RAG | Comentario
2026-10-10 | 0 % | ROJO | Venció el plazo original sin ejecución
2026-11-20 | 20 % | ROJO | Escalada a Rectorado (acta GB6-ACT-ESC-01); nuevo plazo 2027-01-20
7. Comunicación y cambios al SGPI
Se informará al Comité de Gobierno Digital y Privacidad, a Tesorería y a la OTI. Cambios: GB6-PRC-NC-01 v4.0, actualización del riesgo en GB1-PTR-01 y del indicador en GB8-KPI-TAB-01.
8. Cierre
Cierre de acciones | Eficacia verificada por OSI / DPO | Estado
Pendiente | Pendiente | ABIERTA — ROJO (escalada)
Documento sintético elaborado por el Grupo B6 para el caso académico UNSA. No contiene datos personales reales de titulares.