# Fase 1 – Del prompt suelto al proceso reutilizable

## 1.1 Prompt inicial ("a mano")
Así lo pediría una persona sin un proceso definido:

```
Hola, trabajo en una clínica en Lima. Tenemos historias clínicas en un sistema en la nube,
un formulario web para citas, enviamos promociones por WhatsApp y tenemos cámaras.
¿Cumplimos con la ley de protección de datos y con la ISO 27701? Dime qué nos falta.
```

**Evidencia:** `capturas/A1-prompt-sin-skill.png` y respuesta completa en `Documentos_respuesta/Brechas_Proteccion_Datos_Clinica.docx` (Claude Opus 5.5, sin skill).

### Resultado observado
Claude entregó una lista de "lo que suele faltar" por frente (general, historias clínicas en la nube, formulario web, WhatsApp, cámaras) y aclaró que sin documentos no podía afirmar si la clínica cumple. Fue correcta y útil como orientación, pero **no es una evaluación**.

| Aspecto | Qué hizo el prompt suelto |
|---------|---------------------------|
| ¿Consejos o evaluación? | Checklist de brechas "frecuentes", sin decir cuáles tiene esta clínica |
| Referencias | Correctas, sin GDPR (Ley 29733, D.S. 016-2024-JUS, Directiva 01-2020-JUS/DGTAIPD, normas de salud), pero sin artículo ni cláusula ISO por brecha |
| Rol | Lo infirió (clínica = responsable, nube = encargado), pero no lo preguntó ni lo usó para elegir controles |
| Tratamientos | Separados por frente, sin inventario (finalidad, datos, base legal, plazos) |
| Información faltante | No preguntó; respondió con lo que "suele faltar" |
| Clasificación e índice | No hay |
| Priorización | Solo "WhatsApp suele ser el punto más débil" y "primero la ley, luego la ISO"; sin riesgo, responsables ni plazos |
| Reproducibilidad | Texto libre, sin garantía de repetirse |

**A favor del prompt suelto:** mencionó normas sectoriales (Directiva de videovigilancia, NT de historia clínica del MINSA, Ley 30024) que el skill no incluye → mejora propuesta.

## 1.2 ¿Qué se repite cada vez?
Al analizar varias evaluaciones, siempre aparecen los mismos cuatro elementos:

| Elemento | Qué se repite | Cómo se estandariza |
|----------|---------------|---------------------|
| **Entradas** | Datos de la organización, rol (responsable/encargado), alcance, tratamientos, evidencias | Tabla de entradas E1–E6 y cuestionario de contexto |
| **Pasos** | Entender el contexto → listar tratamientos → comparar con la norma → calificar → recomendar → redactar | 6 pasos numerados en el SKILL.md |
| **Criterios** | Qué significa "cumple", cuándo una brecha es grave, qué controles revisar | Matriz fija de controles + criterios C/P/NC/N/A/SE + matriz de riesgo |
| **Formato de salida** | Resumen, inventario, matriz, brechas, hoja de ruta | Plantilla `informe-brechas.md` con secciones fijas |

## 1.3 Procedimiento genérico
```
ENTRADAS                          PASOS                                   SALIDA
─────────                         ─────                                   ──────
E1 Organización    ┐   1. Recopilar contexto (≤5 preguntas)          Informe de brechas:
E2 Rol             │   2. Inventariar tratamientos                     1. Resumen ejecutivo
E3 Alcance         ├─► 3. Contrastar con la matriz de controles  ─►    2. Inventario
E4 Tratamientos    │   4. Clasificar (C/P/NC/N/A/SE) + riesgo          3. Índice por dominio
E5 Evidencias      │   5. Recomendar (acción, responsable, plazo)      4. Matriz detallada
E6 Versión norma   ┘   6. Generar el informe con la plantilla          5. Brechas y recomendaciones
                                                                       6. Hoja de ruta
                                                                       7. Limitaciones
```

## 1.4 Tabla comparativa: prompt suelto vs. proceso reutilizable
| Criterio | Prompt suelto | Proceso reutilizable (skill) | ¿Por qué conviene el segundo? |
|----------|---------------|------------------------------|-------------------------------|
| Entradas | Lo que el usuario recuerde escribir | Entradas definidas (E1–E6); pregunta lo que falta | Evita evaluaciones con información incompleta |
| Rol responsable/encargado | Lo infiere, pero no lo pregunta ni lo usa para elegir controles | Se determina en el paso 1 y define qué controles aplican | ISO 27701 y la Ley 29733 imponen obligaciones distintas a cada rol |
| Cobertura | Depende de lo que el modelo "recuerde" | 28 controles fijos (bloque C) + 8 (bloque E) | Ningún dominio se omite |
| Referencias normativas | Normas correctas en general, pero sin artículo ni cláusula por brecha | Cada control mapeado a cláusula ISO + artículo de la Ley/Reglamento | Trazabilidad y menos alucinaciones |
| Granularidad | Por frente, como checklist, sin inventario | Por tratamiento, con inventario | Las brechas reales están en los tratamientos concretos |
| Clasificación | Inexistente o subjetiva | C/P/NC/N/A/SE con reglas de desempate | Dos evaluadores llegan al mismo resultado |
| Riesgo y prioridad | No hay | Impacto × probabilidad → plazo | Permite planificar y asignar presupuesto |
| Medición | No hay | Índice de cumplimiento global y por dominio | Permite comparar en el tiempo (línea base) |
| Formato | Texto libre, sin garantía de repetirse | Plantilla fija de 8 secciones | Entregable profesional y comparable |
| Hechos no proporcionados | No pregunta: lista lo que "suele faltar" | Se marcan "Sin evidencia" | Honestidad del diagnóstico |
| Límites | Aviso breve de no asesoría legal | Aviso de no asesoría legal + limitaciones | Uso responsable |
| Reutilización | Se reescribe cada vez | Se invoca automáticamente por su descripción | Ahorra tiempo y escala a otros casos |
| Mantenimiento | Imposible | Se actualiza un archivo de referencias (p. ej., nuevo Reglamento) | La norma cambia; el proceso se adapta sin rehacerse |
