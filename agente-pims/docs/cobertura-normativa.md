# Cobertura normativa de Remedia: cláusulas y controles

> La numeración ISO/IEC 27701 corresponde a la edición **2019**, la misma que usa la matriz del skill. En la 2019, la cláusula 5.8 extiende la mejora de ISO/IEC 27001 (cl. 10). En la edición **2025**, ISO/IEC 27701 es una norma independiente y la acción correctiva está en su propia **cláusula 10.2**. Los artículos de la Ley N.° 29733 y del Reglamento (D.S. 016-2024-JUS) deben verificarse en el texto oficial vigente.

Remedia se ocupa principalmente de la **mejora del sistema de gestión**: no conformidad, acción correctiva y mejora continua. Atiende la norma en tres niveles:

1. **Núcleo:** cláusula 10.2 (no conformidad y acción correctiva) y 10.1 (mejora continua).
2. **Cláusulas de apoyo:** tratamiento del riesgo, información documentada, seguimiento y medición, y revisión por la dirección.
3. **Controles corregidos:** los 36 controles de la matriz ISO/IEC 27701 ↔ Ley 29733 que pueden aparecer como brecha y que cada plan cita.

---

## Nivel 1: Núcleo, cláusula 10.2 literal por literal

| Literal (ISO/IEC 27001:2022 cl. 10.2 · 27701:2019 cl. 5.8 · 27701:2025 cl. 10.2) | Requisito | Cómo lo cumple Remedia | Dónde se fuerza |
|---|---|---|---|
| **a)** Reaccionar ante la no conformidad: controlarla, corregirla y hacer frente a sus consecuencias | Corrección inmediata | Contención obligatoria en cada plan correctivo (o "No requiere" justificado), en **≤ 7 días** si la brecha expone datos a diario o afecta datos sensibles. El responsable marca la contención ejecutada y el tablero mide si fue **a tiempo** | `validar_plan_datos` (≤ 7 d); `SeguimientoPlan.contencion_ejecutada`; KPI "Contención a tiempo" |
| **b)** Evaluar la necesidad de acciones para eliminar las causas: revisar la NC, determinar sus causas y si existen NC similares | Análisis de causa raíz | **5 porqués** (3–5 niveles) y una categoría (Gobierno, Procedimiento, Personas, Tecnología, Proveedores, Documentación). Las brechas que comparten causa se **agrupan** en un plan. Se rechaza "error humano" y "falta de presupuesto". La **reincidencia** detecta NC similares entre ciclos | `CAUSAS_PROHIBIDAS`, `CATEGORIAS_CAUSA`; agrupación en `crear_plan`; `tablero().reincidencia` |
| **c)** Implementar cualquier acción necesaria | Acciones correctivas | De 1 a 4 acciones por plan con un entregable verificable, **un solo responsable** y plazo según el riesgo (Alto ≤ 90, Medio ≤ 180, Bajo ≤ 365 días). Fechas límite y **vencimientos** calculados por código | `validar_plan_datos`; `fecha_limite`, `plan_vencido` |
| **d)** Revisar la eficacia de las acciones correctivas | Verificación de eficacia | Cada plan define **indicador, meta, método y fecha** (30–90 días tras el cierre). El **agente verificador** acepta o rechaza la evidencia de cada acción y dictamina Cerrada, Eficaz o No eficaz. Sin evidencia no se cierra una acción y sin medición no se dictamina eficacia | `dictaminar_acciones`, `dictaminar_plan` (reglas en código) |
| **e)** Hacer cambios en el sistema de gestión, si es necesario | Actualizar el sistema | Si el plan es **No eficaz**, el verificador **replantea** el análisis (nueva causa raíz distinta a la anterior, nuevas acciones). El plan pasa a **versión +1** y conserva el historial | `replantear_plan`; `PlanAccion.version`, `historial` |
| **f)** Información documentada sobre la naturaleza de las NC y las acciones tomadas | Registro | Brechas, planes, acciones, evidencias aceptadas, dictámenes, versiones y **traza** de cada decisión de los agentes en PostgreSQL. Plan exportable en HTML/PDF/Markdown | `models.py`, `TrazaAgente`, `informe.plan_acciones` |
| **g)** Información documentada sobre los resultados de toda acción correctiva | Resultados | Estado final de cada plan, medición del indicador, dictamen fundamentado y fechas de cierre y eficacia | `PlanAccion.medicion`, `dictamen`, `fecha_eficacia`; `SeguimientoPlan` |

### Cláusula 10.1: Mejora continua
| Requisito | Implementación |
|---|---|
| Mejorar continuamente la idoneidad, adecuación y eficacia del sistema de gestión | **Ciclos de remediación**: evaluar → planificar → verificar → reevaluar. Cada ciclo nuevo se compara con los anteriores (indicador de reincidencia) y el índice de cumplimiento del informe de origen se registra para ver la evolución |

---

## Nivel 2: Cláusulas de apoyo

| Cláusula | Requisito | Implementación en Remedia |
|---|---|---|
| **27001 6.1.3 / 27701 5.4.1.3** | Tratamiento de los riesgos | Los planes se priorizan por el riesgo de la brecha (el más alto del grupo) y se numeran AC-01… en orden de riesgo y de dependencia |
| **27001 7.5 / 27701 5.5.5** | Información documentada | Toda la información del ciclo se guarda con trazabilidad y control de acceso |
| **27001 9.1 / 27701 5.7** | Seguimiento, medición, análisis y evaluación | Tablero de la §4 de los criterios: **avance** (planes cerrados/total), **eficacia** (eficaces/verificados, meta ≥ 90 %), **vencidas** (meta 0), **contención a tiempo** (meta 100 %), **reincidencia** (meta 0), causa raíz por categoría y cronograma |
| **27001 9.3 / 27701 5.7** | Revisión por la dirección (entradas: estado de las acciones, NC y acciones correctivas, resultados de seguimiento) | El plan exportado y el tablero son la entrada directa para la revisión por la dirección |
| **27001 5.3 / 27701 5.3** | Roles y responsabilidades | Un solo rol responsable por acción; las dependencias se hacen explícitas (p. ej., "designar al oficial de datos" antes que otros planes) |
| **27001 7.2 y 7.3 / 27701 5.5** | Competencia y concienciación | Las causas de categoría **Personas** generan acciones de formación con evidencia de asistencia |
| **27001 9.2 / 27701 5.7** | Auditoría interna (origen de las NC) | Entrada A1: brechas del informe de evaluación (Priva) o del agente evaluador opcional |

---

## Nivel 3: Controles que Remedia corrige (ISO/IEC 27701 ↔ Ley 29733)

Cada brecha importada conserva sus controles. Cada plan cita la **cláusula ISO** y el **artículo de la ley** de los controles que corrige (campo "Referencias" del plan).

| Dominio | Controles | ISO/IEC 27701:2019 | Ley 29733 / Reglamento | Planes típicos (caso NovaSalud) |
|---|---|---|---|---|
| G – Gobierno | G1–G8 | 5.2, 5.3, 6.2.1.1, 6.3.1.1, 6.4.2.2, 6.13.1.1, 6.13.1.5, 7.4, A.7.2.5, A.7.2.8 | Art. 9, 16, 28, 29, 34; Regl.: oficial de datos, incidentes, EIPD, privacidad por diseño | Designar oficial (dependencia crítica), procedimiento de incidentes, inscripción de bancos, EIPD |
| L – Licitud e información | L1–L4 | A.7.2.1–A.7.2.4, A.7.3.2, A.7.3.3 | Art. 4, 5, 6, 13, 14, 18 | Cámara del vestidor, consentimiento premarcado, aviso de privacidad |
| D – Derechos ARCO | D1–D4 | A.7.3.1, A.7.3.4–A.7.3.10 | Art. 13, 19–24 | Procedimiento ARCO, baja en WhatsApp |
| M – Minimización y ciclo de vida | M1–M4 | A.7.4.1–A.7.4.8 | Art. 7, 8, 9, 16 | Formulario de citas, plazos de conservación, CV desde 2018 |
| R – Terceros y transferencias | R1–R4 | A.7.2.6, A.7.2.7, A.7.5.1–A.7.5.4, 6.12.1.2 | Art. 11, 15, 18, 28, 30 | Adenda de encargo con MediCloud, flujo a EE. UU. |
| S – Seguridad | S1–S4 | 6.4.1.2, 6.6.x, 6.7.1.1, 6.8, 6.9.x, 6.10.2.4, A.7.4.9 | Art. 9, 16, 17 | Accesos a la HC, cifrado de laptops |
| E – Encargado | E1–E8 | B.8.2.1–B.8.5.8 | Art. 15, 30 | (si la organización actúa como encargado) |

La matriz completa está en `/controles` dentro de la aplicación y en `skills/evaluacion-pims/referencias/matriz-controles.md`.

---

## Controles aplicados a la propia aplicación (privacidad y seguridad por diseño)

| Control | ISO/IEC 27701 / Ley 29733 | Implementación |
|---------|---------------------------|----------------|
| Control de acceso | 6.6.1.2, 6.6.2.1 · Art. 16 | Login obligatorio, comparación de credenciales en tiempo constante, cookie de sesión HttpOnly/SameSite y CSRF en todos los POST |
| Cifrado en tránsito | 6.7.1.1, A.7.4.9 · Art. 16 | Caddy con TLS automático y HSTS (perfil `https`); `SESSION_COOKIE_SECURE=true` |
| Mínimo privilegio | 6.6.2.2 | El contenedor corre con un usuario sin privilegios y PostgreSQL no publica puertos |
| Registros de eventos | 6.9.4.1 | Traza de cada llamada al modelo y de cada herramienta, más el log de acceso de Gunicorn |
| Gestión de secretos | 6.7.1.1, 6.10.2.4 · Art. 17 | Claves en `.env` (excluido de Git y de la imagen) |
| Respaldo | 6.9.3.1 · Art. 16 | Volumen `pgdata`; ver `pg_dump` en el README |
| Minimización | A.7.4.1 · Art. 7 | Se registran brechas, evidencias y mediciones, no datos de titulares |
| **Flujo transfronterizo** | A.7.5.1, A.7.5.2 · **Art. 15** | Las brechas y evidencias se envían a la API del proveedor del modelo (Gemini o Claude, fuera del Perú). En el plan gratuito de Gemini, Google puede usar los datos para mejorar sus productos: usar solo casos ficticios. Con Ollama local (`LLM_PROVIDER=openai_compat`) no hay flujo transfronterizo |
| Supervisión humana | A.7.3.10 · Art. 23 | El estado de cada brecha se revisa antes de planificar; los dictámenes del verificador son orientativos y debe revisarlos el oficial de datos personales |
| Eliminación | A.7.4.5, A.7.4.8 · Art. 8 | "Eliminar organización" borra en cascada ciclos, brechas, planes, seguimientos y traza |
