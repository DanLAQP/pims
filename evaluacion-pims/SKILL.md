---
name: evaluacion-pims
description: Evalúa el cumplimiento de privacidad (gap analysis) de una organización frente a ISO/IEC 27701 y la Ley N.° 29733 de Protección de Datos Personales del Perú y su Reglamento. Usar cuando el usuario pida evaluar, auditar, diagnosticar o medir brechas de cumplimiento de privacidad o protección de datos personales de una organización, área o tratamiento, o cuando pida un informe de brechas PIMS. No usar para redactar contratos, emitir opiniones legales vinculantes ni para tareas de seguridad técnica (pentesting, configuración de sistemas).
---

# Evaluación de cumplimiento PIMS (ISO/IEC 27701 + Ley 29733)

## Propósito
Producir un **informe de brechas** reproducible: cada tratamiento de datos personales de la organización se contrasta con un conjunto fijo de controles, se clasifica con criterios objetivos y se acompaña de recomendaciones priorizadas.

## Entradas requeridas
| # | Entrada | Obligatoria | Si falta |
|---|---------|-------------|----------|
| E1 | Nombre, sector y tamaño de la organización | Sí | Preguntar |
| E2 | Rol frente a los datos: **titular del banco de datos / responsable (controller)**, **encargado (processor)** o ambos | Sí | Preguntar; si no lo sabe, inferir con la pregunta "¿decide usted para qué se usan los datos o los trata por encargo de otro?" |
| E3 | Alcance: toda la organización, un área o un tratamiento específico | Sí | Asumir "toda la organización" y declararlo |
| E4 | Lista de tratamientos / bancos de datos (o descripción de procesos para inferirlos) | Sí | Ejecutar el paso 2 con preguntas guiadas |
| E5 | Evidencias o descripción de prácticas actuales (políticas, avisos, contratos, registros, medidas de seguridad) | Recomendada | Evaluar con lo declarado y marcar la confianza como "Baja" |
| E6 | Versión de la norma a usar (ISO/IEC 27701:2019 o :2025) | No | Usar el mapeo de `referencias/iso27701-controles.md` y declararlo |

**Regla:** no inventar hechos sobre la organización. Si un dato no fue proporcionado, el control se marca **"Sin evidencia"**, no "Cumple".

## Pasos

### Paso 1 – Recopilar el contexto de la organización
1. Verificar que estén E1–E4. Si falta alguna obligatoria, hacer **como máximo 5 preguntas** a la vez, agrupadas y concretas (ver `referencias/cuestionario-contexto.md`).
2. Registrar: sector, número aproximado de titulares de datos, si trata **datos sensibles** (salud, biométricos, origen racial, ideología, vida sexual, ingresos económicos, etc.), si hay **flujo transfronterizo** (p. ej., nube en el extranjero) y si existen **encargados** (proveedores que tratan datos).
3. Determinar el rol (E2). Esto define qué controles aplican:
   - Responsable/titular del banco → controles del bloque **C (responsable)**.
   - Encargado → controles del bloque **E (encargado)**.
   - Ambos → los dos bloques.

### Paso 2 – Identificar los tratamientos de datos
1. Construir el **inventario de tratamientos** con la tabla de la sección 2 de la plantilla: nombre, finalidad, categorías de titulares, categorías de datos, ¿sensibles?, base de legitimación, origen, destinatarios/encargados, transferencia internacional, plazo de conservación, sistema/soporte.
2. Si el usuario solo describe procesos ("tenemos planilla, web con formulario de contacto, cámaras"), **inferir** los tratamientos y pedir confirmación.
3. Señalar cada tratamiento que deba estar inscrito como banco de datos ante el Registro Nacional de Protección de Datos Personales.

### Paso 3 – Contrastar cada tratamiento con los controles
1. Cargar `referencias/matriz-controles.md` (matriz unificada ISO/IEC 27701 ↔ Ley 29733 ↔ Reglamento).
2. Evaluar los **controles organizacionales** (gobierno, políticas, responsable de datos, registro, incidentes) una sola vez para toda la organización.
3. Evaluar los **controles por tratamiento** (finalidad, consentimiento, información, minimización, conservación, encargados, transferencias, seguridad) para cada tratamiento del inventario.
4. Para cada control registrar: evidencia observada (o "no proporcionada"), hallazgo y referencia normativa exacta (cláusula ISO + artículo de la ley/reglamento).

### Paso 4 – Clasificar
Aplicar estrictamente `referencias/criterios-clasificacion.md`:
- **Cumple (C):** el control existe, está documentado y hay evidencia de que se aplica.
- **Parcial (P):** existe pero incompleto, no documentado, no aplicado de forma consistente o sin evidencia de aplicación.
- **No cumple (NC):** no existe o contradice la norma.
- **No aplica (N/A):** justificar por qué (p. ej., no hay transferencias internacionales).
- **Sin evidencia (SE):** no hay información suficiente para decidir; se trata como riesgo hasta que se verifique.

Asignar a cada brecha (P, NC, SE) un **nivel de riesgo** Alto / Medio / Bajo según la tabla del mismo archivo (se eleva un nivel si involucra datos sensibles o transferencia internacional).

Calcular el **índice de cumplimiento**: `(C + 0,5 × P) / (total − N/A) × 100`, global y por dominio.

### Paso 5 – Proponer recomendaciones
Para cada brecha, una recomendación que sea:
- **Concreta** (qué entregable o acción: "aprobar política de conservación con plazos por banco de datos", no "mejorar la conservación").
- **Asignable** (rol responsable sugerido).
- **Priorizada**: Alto → 0–3 meses, Medio → 3–6 meses, Bajo → 6–12 meses.
- **Trazable** a la referencia normativa.
Agrupar al final en una **hoja de ruta** por horizonte temporal.

### Paso 6 – Generar el informe
1. Usar `plantillas/informe-brechas.md` **sin alterar el orden de las secciones**.
2. Completar todas las secciones; si una no tiene contenido, escribir "No aplica" con la justificación.
3. Incluir siempre la sección de **limitaciones** y el aviso: *"Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante."*
4. Indicar el nivel de confianza (Alta / Media / Baja) según la cantidad de evidencia documental recibida.

## Reglas de calidad (verificar antes de entregar)
- [ ] Cada control evaluado cita cláusula ISO **y** artículo de la Ley 29733 o del Reglamento cuando corresponda.
- [ ] Ningún "Cumple" sin evidencia descrita.
- [ ] Todas las brechas tienen riesgo, recomendación, responsable y plazo.
- [ ] El índice de cumplimiento coincide con el conteo de la matriz.
- [ ] Los supuestos están listados en "Limitaciones".
- [ ] Las referencias normativas se presentan como orientativas: el usuario debe verificar la versión vigente (Reglamento aprobado por D.S. N.° 016-2024-JUS; ISO/IEC 27701 versión aplicable).

## Fuera de alcance
- Opiniones legales vinculantes, defensa ante la Autoridad Nacional de Protección de Datos Personales o cálculo exacto de multas para un caso real.
- Redacción completa de contratos o políticas (se puede sugerir el contenido mínimo, no el documento final).
- Auditoría técnica de seguridad (pruebas de intrusión, revisión de configuraciones).
- Normativas de otros países, salvo como comparación breve.

## Archivos del skill
- `referencias/matriz-controles.md` – matriz unificada de controles usada en el paso 3.
- `referencias/iso27701-controles.md` – resumen de controles ISO/IEC 27701 (Anexos A y B, versión 2019) y nota sobre la versión 2025.
- `referencias/ley29733-articulos.md` – artículos clave de la Ley 29733 y su Reglamento.
- `referencias/criterios-clasificacion.md` – criterios de clasificación y riesgo.
- `referencias/cuestionario-contexto.md` – preguntas para el paso 1.
- `plantillas/informe-brechas.md` – formato del informe de salida.
