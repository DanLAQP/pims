---
archivo: 6_Skill_y_criterios_del_agente/SKILL.md
titulo: ---
uso: Skill acciones-correctivas: reglas y criterios del agente.
---

---
name: acciones-correctivas
description: Convierte las brechas (No cumple y Parcial) de un informe de evaluación PIMS en planes de acción correctiva según la cláusula 10 de ISO/IEC 27001 / ISO/IEC 27701 y la Ley N.° 29733 del Perú, con contención, causa raíz, acciones, responsable, plazo, evidencia de cierre y verificación de eficacia. Usar cuando el usuario pida planes de acción, acciones correctivas, tratamiento de no conformidades o seguimiento de brechas de privacidad, sobre todo a partir de un informe del skill "evaluacion-pims". No usar para hacer el diagnóstico (eso es evaluacion-pims), redactar contratos o políticas completas ni dar asesoría legal vinculante.
---

# Acciones correctivas PIMS (ISO/IEC 27701 cl. 10 + Ley 29733)

## Propósito
Tomar las brechas de un informe de evaluación PIMS y producir un **plan de acciones correctivas** trazable. Cada no conformidad queda con contención, causa raíz, acción que elimina la causa, responsable, plazo, evidencia de cierre y verificación de eficacia. Es el paso siguiente a `evaluacion-pims`: **Priva diagnostica → este skill corrige**.

## Base normativa
- ISO/IEC 27001:2022, cl. 10.2 "No conformidad y acción correctiva" (a: reaccionar y contener; b: analizar la causa; c: implementar; d: revisar la eficacia; e: actualizar el sistema; f-g: conservar la información documentada). ISO/IEC 27701:2019 la extiende en su cl. 5.8; en la edición 2025 es la cl. 10 de la propia norma.
- ISO/IEC 27001:2022, cl. 10.1 "Mejora continua".
- Ley 29733 y Reglamento D.S. N.° 016-2024-JUS: la referencia de cada brecha se toma del informe de evaluación. Verificar artículos y plazos en el texto oficial vigente.

## Entradas requeridas
| # | Entrada | Obligatoria | Si falta |
|---|---------|-------------|----------|
| A1 | Brechas del informe de evaluación: ID, controles, descripción, estado (NC/P/SE), riesgo y recomendación | Sí | Pedir el informe o la tabla de brechas; no inventar brechas |
| A2 | Organización, sector y roles disponibles (gerencia, TI, legal, RR. HH., oficial de datos…) | Sí | Usar los responsables sugeridos en el informe y declararlo |
| A3 | Fecha de inicio del plan | No | Usar la fecha actual |
| A4 | Restricciones: presupuesto, personal, dependencias de proveedores | No | Declarar "sin restricciones informadas" |

**Regla:** no inventar hechos. Si la causa de una brecha no puede deducirse del informe, se plantea como **hipótesis de causa** y la primera acción es confirmarla.

## Pasos

### Paso 1 – Filtrar y agrupar las brechas
1. Tomar las brechas **NC** y **P**. Las **SE** no reciben acción correctiva: generan una **acción de verificación** (recopilar evidencia y reevaluar el control).
2. Agrupar en un mismo plan las brechas que comparten causa raíz (p. ej., G2 sin oficial de datos explica varias brechas de gobierno). Un plan puede cubrir varias brechas; cada brecha debe quedar en un plan.
3. Numerar los planes **AC-01, AC-02…** en orden de riesgo (Alto primero) y conservar los ID de brecha (B1…) y de control (G1, L3…).

### Paso 2 – Contención (corrección inmediata, cl. 10.2 a)
Si la brecha expone datos **cada día** (recolección, acceso, envío) o afecta **datos sensibles**, definir una acción de contención en **≤ 7 días** que detenga el daño aunque no elimine la causa (retirar la cámara, desmarcar la casilla, cifrar equipos, suspender envíos). Si no hace falta, escribir "No requiere" y por qué.

### Paso 3 – Causa raíz (cl. 10.2 b)
1. Aplicar **5 porqués** (de 3 a 5 niveles) partiendo del hallazgo.
2. Clasificar la causa en **una** categoría de `referencias/criterios-acciones.md`: Gobierno, Procedimiento, Personas, Tecnología, Proveedores, Documentación.
3. La causa debe ser algo que la organización controla. "Falta de presupuesto" o "error humano" no son causa raíz: seguir preguntando.

### Paso 4 – Acciones correctivas (cl. 10.2 c)
1. Entre 1 y 4 acciones por plan que **eliminen la causa**, no solo el síntoma.
2. Cada acción es concreta (entregable verificable), asignable (un rol responsable, no "todos") y con plazo en días desde el inicio.
3. Plazos por riesgo: **Alto ≤ 90 días**, **Medio ≤ 180**, **Bajo ≤ 365**. Contención ≤ 7 días.
4. Marcar dependencias entre planes (p. ej., varias acciones requieren primero designar al oficial de datos).

### Paso 5 – Evidencia de cierre y verificación de eficacia (cl. 10.2 d)
1. **Evidencia de cierre:** documentos o registros que prueban que la acción se ejecutó (política firmada, adenda, captura de configuración, acta).
2. **Verificación de eficacia:** indicador medible, meta, método y fecha (de 30 a 90 días después del cierre). Una acción cerrada sin verificar no es eficaz.
3. **Estado esperado del control** tras la verificación (normalmente C). Si la verificación falla, el plan se reabre como **No eficaz** y se repite el análisis de causa.

### Paso 6 – Generar el plan
1. Usar `plantillas/plan-acciones.md` sin alterar el orden de las secciones.
2. Incluir el tablero de seguimiento (indicadores de `referencias/criterios-acciones.md`, sección 4).
3. Incluir siempre: *"Este plan es una propuesta técnica orientativa y no constituye asesoría legal vinculante."*

## Reglas de calidad (verificar antes de entregar)
- [ ] Toda brecha NC y P del informe está en un plan; las SE tienen acción de verificación.
- [ ] Cada plan tiene causa raíz con porqués y categoría; ninguna causa es "error humano" o "falta de presupuesto".
- [ ] Cada acción tiene un solo rol responsable, plazo en días y evidencia de cierre.
- [ ] Cada plan tiene indicador de eficacia con meta y fecha.
- [ ] Los plazos respetan el riesgo (Alto ≤ 90 días) y la contención ≤ 7 días.
- [ ] Se citan la cláusula ISO y el artículo de la ley del control afectado.

## Fuera de alcance
- Hacer el diagnóstico de brechas (usar `evaluacion-pims`).
- Redactar las políticas, contratos o procedimientos completos (solo su contenido mínimo).
- Asesoría legal vinculante, defensa ante la ANPD o cálculo de multas.

## Archivos del skill
- `referencias/criterios-acciones.md` – categorías de causa raíz, plazos, estados e indicadores de seguimiento.
- `plantillas/plan-acciones.md` – formato del plan de salida.
