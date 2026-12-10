---
archivo: 6_Skill_y_criterios_del_agente/criterios-acciones.md
titulo: Criterios para acciones correctivas
uso: Skill acciones-correctivas: reglas y criterios del agente.
---

# Criterios para acciones correctivas

## 1. Categorías de causa raíz
| Categoría | Se asigna cuando la causa es… | Ejemplo |
|-----------|-------------------------------|---------|
| Gobierno | Nadie tiene asignada la responsabilidad o la dirección no la ha priorizado | No hay oficial de datos; "TI ve el tema" |
| Procedimiento | No existe un proceso definido o no cubre el caso | No hay procedimiento ARCO ni de incidentes |
| Personas | El personal no conoce la obligación o no tiene la competencia | Marketing no sabe que la casilla premarcada no vale |
| Tecnología | Un sistema está configurado de forma contraria a la privacidad | Perfiles de MediCloud sin mínimo privilegio |
| Proveedores | La relación con un tercero no está regulada o no se controla | Contrato de licencia sin cláusulas del Art. 30 |
| Documentación | El documento existe pero está desactualizado o incompleto | Política de 2019 sin plazos ni transferencias |

## 2. Tipos de acción
| Tipo | Qué hace | Cláusula |
|------|----------|----------|
| Contención | Detiene el daño ya; no elimina la causa | 27001 cl. 10.2 a |
| Correctiva | Elimina la causa para que no se repita | 27001 cl. 10.2 c |
| Verificación | Recopila evidencia de un control "Sin evidencia" y lo reevalúa | 27001 cl. 9.1 |

## 3. Plazos y estados
| Riesgo de la brecha | Contención | Cierre de acciones | Verificación de eficacia |
|---------------------|-----------|--------------------|--------------------------|
| Alto | ≤ 7 días | ≤ 90 días | 30–60 días después del cierre |
| Medio | Si aplica | ≤ 180 días | 60–90 días después del cierre |
| Bajo | No | ≤ 365 días | 90 días después del cierre |

| Estado | Significado |
|--------|-------------|
| Abierta | Plan aprobado, sin avance |
| En curso | Al menos una acción iniciada |
| Cerrada | Todas las acciones ejecutadas con evidencia; falta verificar eficacia |
| Eficaz | El indicador alcanzó la meta; el control pasa al estado esperado |
| No eficaz | El indicador no alcanzó la meta; se reabre y se repite el análisis de causa |

## 4. Indicadores de seguimiento del plan
| Indicador | Fórmula | Meta orientativa |
|-----------|---------|------------------|
| Avance del plan | planes cerrados o eficaces / total × 100 | 100 % al vencer el último plazo |
| Eficacia | planes eficaces / planes verificados × 100 | ≥ 90 % |
| Vencidas | planes no cerrados con fecha de compromiso pasada | 0 |
| Contención a tiempo | contenciones ejecutadas en ≤ 7 días / contenciones requeridas × 100 | 100 % |
| Reincidencia | brechas que reaparecen en la siguiente evaluación | 0 |
