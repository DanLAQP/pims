# Criterios de clasificación y riesgo

## 1. Estado de cumplimiento
| Código | Estado | Se asigna cuando… | Ejemplo |
|--------|--------|-------------------|---------|
| C | Cumple | El control **existe**, está **documentado** y hay **evidencia de aplicación** (registros, capturas, actas). | Aviso de privacidad publicado en el formulario web con todo el contenido del Art. 18. |
| P | Parcial | Se cumple **al menos uno** de los tres elementos, pero no todos: existe pero no está documentado; está documentado pero no se aplica; o se aplica solo en parte del alcance. | Hay una política de privacidad, pero no menciona los plazos de conservación. |
| NC | No cumple | El control **no existe** o la práctica **contradice** la norma. | Se envían datos de salud a un proveedor en EE. UU. sin contrato ni análisis de nivel adecuado. |
| N/A | No aplica | El supuesto del control no se presenta en el alcance. **Justificar siempre.** | R2 en un tratamiento sin flujo transfronterizo. |
| SE | Sin evidencia | El usuario no proporcionó información suficiente. Cuenta como brecha hasta que se verifique. | No se mencionó si existen contratos con proveedores. |

**Reglas de desempate**
1. Ante la duda entre C y P → **P**.
2. Ante la duda entre P y NC → elegir NC si el tratamiento incluye **datos sensibles**; si no, P.
3. Una declaración verbal sin documento ("sí lo hacemos") vale como máximo **P**.

## 2. Nivel de riesgo de la brecha
Riesgo = Impacto × Probabilidad (escala 1–3) → Alto (6–9), Medio (3–4), Bajo (1–2).

| Impacto | Criterio |
|---------|----------|
| 3 – Alto | Afecta datos sensibles, menores o a más de 10 000 titulares; o constituye infracción grave o muy grave |
| 2 – Medio | Afecta datos no sensibles de un volumen relevante; o constituye infracción leve o grave |
| 1 – Bajo | Defecto formal o documental sin exposición directa de los datos |

| Probabilidad | Criterio |
|--------------|----------|
| 3 – Alta | NC en un control que se ejecuta a diario (recolección, acceso, envío) |
| 2 – Media | P, o NC en un control periódico |
| 1 – Baja | Defecto puntual con controles compensatorios |

**Agravantes:** subir un nivel (máximo Alto) si hay **flujo transfronterizo** sin garantías o si el control es **G6 (incidentes)** o **L3 (consentimiento)** sobre datos sensibles.

## 3. Prioridad y plazo de la recomendación
| Riesgo | Prioridad | Horizonte |
|--------|-----------|-----------|
| Alto | 1 | 0–3 meses |
| Medio | 2 | 3–6 meses |
| Bajo | 3 | 6–12 meses |

## 4. Índice de cumplimiento
`Índice (%) = (n.° C + 0,5 × n.° P) / (total de controles evaluados − n.° N/A) × 100`
- SE y NC suman 0.
- Calcular el índice global y por dominio (G, L, D, M, R, S, E).
- Semáforo: ≥ 80 % verde · 50–79 % ámbar · < 50 % rojo.

## 5. Nivel de confianza del informe
| Nivel | Criterio |
|-------|----------|
| Alta | Se revisaron documentos y evidencias para ≥ 70 % de los controles |
| Media | Evidencia documental parcial; el resto se basa en declaraciones |
| Baja | Basado solo en la descripción del usuario |
