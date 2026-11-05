# Matriz unificada de controles (ISO/IEC 27701 ↔ Ley 29733)

Esta es la lista **fija** de controles que el skill evalúa. Usar los ID tal cual en el informe.
- **Ámbito "Org"** = se evalúa una vez para toda la organización.
- **Ámbito "Trat"** = se evalúa por cada tratamiento del inventario.
- Cláusulas ISO según ISO/IEC 27701:2019 (Anexo A = responsable, Anexo B = encargado). Ver `iso27701-controles.md` para la versión 2025.
- "Regl." = Reglamento de la Ley 29733 aprobado por D.S. N.° 016-2024-JUS. Verificar el número de artículo en el texto oficial vigente.

## Bloque C – Organización como RESPONSABLE / titular del banco de datos

### Dominio G – Gobierno
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| G1 | Política de protección de datos personales aprobada por la dirección y comunicada | Org | Política firmada, fecha, difusión | 5.2, 5.3, 6.2.1.1 | Art. 9, 28 |
| G2 | Responsable de protección de datos u oficial de datos personales designado, con funciones definidas | Org | Designación formal, funciones | 6.3.1.1 | Regl. (oficial de datos personales) |
| G3 | Registro/inventario de tratamientos actualizado | Org | Registro con finalidad, datos, plazos, destinatarios | A.7.2.8 | Art. 29, 34 |
| G4 | Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales | Org | Constancia de inscripción por banco | — (requisito local) | Art. 29, 34 |
| G5 | Capacitación y concienciación del personal en protección de datos | Org | Plan, registros de asistencia | 6.4.2.2 | Art. 9, 16 |
| G6 | Procedimiento de gestión de incidentes que afectan datos personales, con notificación a la Autoridad y a los titulares cuando corresponda | Org | Procedimiento, registro de incidentes | 6.13.1.1, 6.13.1.5 | Art. 16; Regl. (notificación de incidentes) |
| G7 | Evaluación de impacto en la privacidad para tratamientos de alto riesgo | Org | EIPD documentadas | A.7.2.5 | Regl. (evaluación de impacto) |
| G8 | Privacidad desde el diseño y por defecto en nuevos proyectos/sistemas | Org | Checklist en gestión de cambios | 7.4, A.7.4.1–A.7.4.4 | Regl. (privacidad por diseño) |

### Dominio L – Licitud, finalidad e información
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| L1 | Finalidad determinada, explícita y lícita, documentada | Trat | Registro de tratamiento | A.7.2.1 | Art. 4, 6 |
| L2 | Base de legitimación identificada (consentimiento o excepción del Art. 14) | Trat | Registro de tratamiento | A.7.2.2 | Art. 13, 14 |
| L3 | Consentimiento previo, informado, expreso e inequívoco, registrado y demostrable; por escrito para datos sensibles | Trat | Formularios, logs, firmas | A.7.2.3, A.7.2.4 | Art. 5, 13.5, 13.6 |
| L4 | Información al titular (aviso/política de privacidad) con el contenido mínimo legal | Trat | Aviso publicado en el punto de recolección | A.7.3.2, A.7.3.3 | Art. 18 |

### Dominio D – Derechos de los titulares (ARCO)
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| D1 | Procedimiento para atender solicitudes de acceso, rectificación, cancelación y oposición dentro de plazo | Org | Procedimiento, canal, registro de solicitudes | A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9 | Art. 19, 20, 21, 22, 24; Regl. |
| D2 | Mecanismo para revocar el consentimiento y oponerse al tratamiento | Trat | Opción de baja, formulario | A.7.3.4, A.7.3.5 | Art. 13, 22 |
| D3 | Control de decisiones basadas únicamente en tratamiento automatizado | Trat | Evaluación, intervención humana | A.7.3.10 | Art. 23 |
| D4 | Comunicación de rectificaciones/supresiones a terceros a quienes se hayan transferido los datos | Org | Procedimiento | A.7.3.7 | Art. 20 |

### Dominio M – Minimización y ciclo de vida
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| M1 | Recolección limitada a lo adecuado, relevante y no excesivo | Trat | Revisión de formularios/campos | A.7.4.1, A.7.4.2, A.7.4.4 | Art. 7 |
| M2 | Datos exactos y actualizados | Trat | Procedimiento de actualización | A.7.4.3 | Art. 8 |
| M3 | Plazos de conservación definidos y eliminación/anonimización segura al vencer | Trat | Política de retención, actas de eliminación | A.7.4.5, A.7.4.7, A.7.4.8 | Art. 8 |
| M4 | Control de archivos temporales y copias | Trat | Procedimiento de borrado | A.7.4.6 | Art. 9, 16 |

### Dominio R – Terceros y transferencias
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| R1 | Contrato con cada encargado con cláusulas de protección de datos (finalidad, seguridad, confidencialidad, devolución/eliminación, subencargo) | Trat | Contratos/adendas | A.7.2.6, 6.12.1.2 | Art. 30 |
| R2 | Flujo transfronterizo con nivel de protección adecuado o garantías/consentimiento | Trat | Análisis del país destino, cláusulas, consentimiento | A.7.5.1, A.7.5.2 | Art. 11, 15 |
| R3 | Registro de transferencias y comunicaciones a terceros | Org | Registro | A.7.5.3, A.7.5.4 | Art. 18; Regl. |
| R4 | Corresponsables identificados con acuerdo de responsabilidades | Trat | Acuerdo | A.7.2.7 | Art. 28 |

### Dominio S – Seguridad
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| S1 | Control de acceso por perfiles y mínimo privilegio a los bancos de datos | Trat | Matriz de accesos, revisiones | 6.6.1.2, 6.6.2.1, 6.6.2.2 | Art. 9, 16 |
| S2 | Cifrado en almacenamiento y transmisión, según la sensibilidad | Trat | Configuraciones, políticas | 6.7.1.1, A.7.4.9 | Art. 16 |
| S3 | Compromisos de confidencialidad del personal y terceros | Org | Cláusulas/NDA | 6.4.1.2, 6.10.2.4 | Art. 17 |
| S4 | Copias de respaldo, registros de acceso (logs) y medidas físicas | Trat | Política de respaldo, logs | 6.8, 6.9.3.1, 6.9.4.1 | Art. 16 |

## Bloque E – Organización como ENCARGADO (procesador)
| ID | Control | Ámbito | Evidencia esperada | ISO/IEC 27701 | Ley 29733 / Regl. |
|----|---------|--------|--------------------|---------------|-------------------|
| E1 | Contrato con el cliente (responsable) que define objeto, finalidad e instrucciones | Org | Contratos | B.8.2.1, B.8.2.2 | Art. 30 |
| E2 | Tratamiento solo según instrucciones; prohibición de uso para fines propios o marketing sin autorización | Org | Políticas internas, controles | B.8.2.2, B.8.2.3 | Art. 30 |
| E3 | Aviso al cliente si una instrucción infringe la normativa | Org | Procedimiento | B.8.2.4 | Art. 30 |
| E4 | Apoyo al cliente para cumplir sus obligaciones (derechos ARCO, EIPD, incidentes) | Org | Procedimientos de asistencia | B.8.2.5, B.8.3.1 | Art. 30 |
| E5 | Registros del tratamiento realizado por encargo | Org | Registro | B.8.2.6 | Art. 30 |
| E6 | Devolución o eliminación de los datos al finalizar el servicio | Org | Actas de devolución/eliminación | B.8.4.2 | Art. 30 |
| E7 | Control de subencargados (autorización previa, comunicación de cambios) | Org | Lista de subencargados, autorizaciones | B.8.5.6, B.8.5.7, B.8.5.8 | Art. 30 |
| E8 | Transferencias internacionales y divulgaciones solo autorizadas, y aviso de requerimientos de autoridades | Org | Registro, procedimiento | B.8.5.1–B.8.5.5 | Art. 15, 30 |

> Los controles S1–S4, G5 y G6 también aplican al encargado.
