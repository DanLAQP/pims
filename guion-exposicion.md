# Guion de exposición – Proyecto PIMS (ISO/IEC 27701 + Ley 29733)

**Duración total sugerida:** 20–22 minutos + 5 minutos de preguntas
**Expositores:** 4 personas

| Parte | Expositor | Tema | Tiempo |
|-------|-----------|------|--------|
| 1 | Persona 1 | Introducción y Fase 1: del prompt suelto al proceso reutilizable | 5 min |
| 2 | Persona 2 | Fase 2: el skill `evaluacion-pims` (entradas, 6 pasos, matriz de controles) | 5–6 min |
| 3 | Persona 3 | Criterios de clasificación, índice, plantilla y el asistente "Priva" | 5–6 min |
| 4 | Persona 4 | Pruebas P1–P5, resultados con NovaSalud, lecciones y cierre | 5 min |

> Las indicaciones entre corchetes **[ ]** son acciones (qué mostrar en pantalla). El texto en cursiva es lo que se dice.

---

## PARTE 1 – Persona 1: Introducción y Fase 1 (≈ 5 min)

### 1.1 Apertura (1 min)
*"Buenos días/tardes. Somos [nombres] y vamos a presentar cómo convertimos una pregunta suelta a una IA en un proceso profesional y repetible para evaluar el cumplimiento de privacidad de una organización."*

*"El marco es doble. Por un lado, la **ISO/IEC 27701**, que es la norma internacional para un Sistema de Gestión de Información de Privacidad, o **PIMS**. Por otro, la **Ley N.° 29733**, Ley de Protección de Datos Personales del Perú, y su nuevo Reglamento, aprobado por el **D.S. 016-2024-JUS**."*

*"El trabajo tiene tres fases: primero analizamos qué pasa cuando alguien le pregunta a la IA 'a mano'; luego construimos un **skill**, es decir, un procedimiento empaquetado que Claude activa automáticamente; y por último creamos un **asistente**, 'Priva', y lo probamos con cinco casos."*

### 1.2 El prompt suelto (1,5 min)
[Mostrar `capturas/A1-prompt-sin-skill.png`]

*"Empezamos como lo haría cualquier persona sin un método. Escribimos: 'Trabajo en una clínica en Lima, tenemos historias clínicas en la nube, un formulario web de citas, promociones por WhatsApp y cámaras. ¿Cumplimos con la ley y con la ISO 27701?'"*

*"La respuesta fue correcta y útil como orientación: separó el análisis por frentes, citó normas peruanas correctas e incluso aclaró que sin documentos no podía afirmar si la clínica cumple. Pero —y este es el punto clave— **no es una evaluación, es un checklist de lo que 'suele faltar'**."*

*"Le faltaba: no preguntó nada, no hizo un inventario de tratamientos, no citó artículo ni cláusula por cada brecha, no clasificó, no midió el cumplimiento con un índice y no priorizó con riesgo, responsable y plazo. Y si lo volvemos a preguntar, la respuesta puede salir distinta."*

*"Hay que ser justos: el prompt suelto mencionó normas sectoriales, como la Directiva de videovigilancia y la norma técnica de historia clínica del MINSA, que nuestro skill no incluye. Eso lo anotamos como mejora."*

### 1.3 ¿Qué se repite siempre? (1 min)
*"Al analizar varias evaluaciones vimos que siempre aparecen cuatro elementos:"*
- *"**Entradas**: quién es la organización, qué rol tiene, el alcance, los tratamientos y las evidencias."*
- *"**Pasos**: entender el contexto, listar tratamientos, comparar con la norma, calificar, recomendar y redactar."*
- *"**Criterios**: qué significa 'cumple' y cuándo una brecha es grave."*
- *"**Formato de salida**: resumen, inventario, matriz, brechas y hoja de ruta."*

*"Si eso se repite, se puede estandarizar. Y eso es exactamente lo que hicimos."*

### 1.4 Procedimiento genérico y comparación (1,5 min)
[Mostrar el diagrama ENTRADAS → PASOS → SALIDA de `fase1-prompt-a-proceso.md`]

*"El procedimiento queda así: seis entradas, de E1 a E6; seis pasos; y una salida fija, el informe de brechas."*

[Mostrar la tabla comparativa 1.4]

*"Destaco cinco diferencias:"*
1. *"**Cobertura**: el prompt depende de lo que el modelo 'recuerde'; el skill tiene **28 controles fijos para el responsable y 8 para el encargado**. Ningún dominio se omite."*
2. *"**Trazabilidad**: cada control está mapeado a una cláusula ISO y a un artículo de la ley. Eso reduce las alucinaciones."*
3. *"**Clasificación objetiva**: con reglas de desempate, dos evaluadores llegan al mismo resultado."*
4. *"**Honestidad**: lo que no se informó se marca 'Sin evidencia', no se asume que cumple."*
5. *"**Mantenimiento**: si cambia la norma, como pasó con el nuevo Reglamento, se actualiza un archivo y el proceso sigue funcionando."*

**Transición:** *"Ahora [Persona 2] les va a mostrar cómo está construido ese skill por dentro."*

---

## PARTE 2 – Persona 2: El skill `evaluacion-pims` (≈ 5–6 min)

### 2.1 Qué es un skill y cómo está organizado (1 min)
[Mostrar la carpeta `evaluacion-pims/`]

*"Un skill es una carpeta con instrucciones que Claude carga cuando la tarea lo requiere. El archivo principal es `SKILL.md`, y su **descripción** es lo que le dice a Claude cuándo usarlo: cuando se pida evaluar, auditar o diagnosticar el cumplimiento de privacidad. También dice cuándo **no** usarlo: redactar contratos, dar opiniones legales vinculantes o hacer pentesting."*

*"La carpeta tiene:"*
- *"`SKILL.md`: el procedimiento."*
- *"`referencias/`: la matriz de controles, el resumen de la ISO 27701, los artículos de la Ley 29733, los criterios de clasificación y el cuestionario de contexto."*
- *"`plantillas/informe-brechas.md`: el formato fijo de salida."*

*"La idea es separar el **cómo** (el procedimiento) del **qué** (la norma). Así, si cambia la norma, solo se toca la referencia."*

### 2.2 Las entradas E1–E6 (1 min)
*"El skill exige seis entradas:"*
- *"E1, la organización: nombre, sector y tamaño."*
- *"E2, el **rol**, que es la más importante: ¿la organización es **responsable**, es decir, decide para qué se usan los datos, o es **encargada**, es decir, los trata por encargo de otro? Si el usuario no lo sabe, el skill pregunta justamente eso."*
- *"E3, el alcance; si no se indica, asume toda la organización y lo declara."*
- *"E4, los tratamientos."*
- *"E5, las evidencias, que son recomendadas; si faltan, la confianza del informe baja."*
- *"E6, la versión de la norma: 2019 o 2025."*

*"Y hay una regla de oro: **no inventar hechos**. Si un dato no fue proporcionado, el control es 'Sin evidencia', nunca 'Cumple'."*

### 2.3 Los 6 pasos (2 min)
*"**Paso 1 – Contexto.** Si falta información, hace **como máximo 5 preguntas** agrupadas, usando el cuestionario. Registra si hay datos sensibles, flujo transfronterizo y encargados. Y con el rol decide qué bloque de controles aplica: bloque C si es responsable, bloque E si es encargado, o ambos."*

*"**Paso 2 – Inventario de tratamientos.** Construye una tabla por tratamiento: finalidad, titulares, datos, si son sensibles, base legal, encargados, transferencias, plazo de conservación y si está inscrito en el Registro Nacional de Protección de Datos Personales. Si el usuario solo describe procesos, el skill **infiere** los tratamientos y pide confirmación."*

*"**Paso 3 – Contrastar.** Aquí entra la matriz. Los controles de organización, como la política o el procedimiento de incidentes, se evalúan **una sola vez**. Los controles de tratamiento, como el consentimiento o la conservación, se evalúan **por cada tratamiento**. Por cada uno se registran la evidencia, el hallazgo y la referencia exacta."*

*"**Paso 4 – Clasificar**, **Paso 5 – Recomendar** y **Paso 6 – Generar el informe**, que les explicará [Persona 3]."*

*"Además, antes de entregar, el skill verifica una lista de **reglas de calidad**: cada control con cita ISO y de la ley, ningún 'Cumple' sin evidencia, todas las brechas con riesgo, responsable y plazo, y que el índice coincida con el conteo."*

### 2.4 La matriz de controles (1,5 min)
[Mostrar `referencias/matriz-controles.md`]

*"Este es el corazón del skill: una matriz unificada que conecta la ISO 27701 con la Ley 29733. Para el **responsable** tiene 28 controles en seis dominios:"*
- *"**G – Gobierno** (G1–G8): política, oficial de datos personales, registro de tratamientos, inscripción de bancos de datos, capacitación, incidentes, evaluación de impacto y privacidad desde el diseño."*
- *"**L – Licitud** (L1–L4): finalidad, base de legitimación, consentimiento y aviso de privacidad."*
- *"**D – Derechos ARCO** (D1–D4): acceso, rectificación, cancelación, oposición, revocación del consentimiento y decisiones automatizadas."*
- *"**M – Minimización** (M1–M4): recolectar solo lo necesario, exactitud, plazos de conservación y archivos temporales."*
- *"**R – Terceros** (R1–R4): contratos con encargados, flujo transfronterizo, registro de transferencias y corresponsables."*
- *"**S – Seguridad** (S1–S4): control de acceso, cifrado, confidencialidad y respaldos y logs."*

*"Y para el **encargado**, el bloque **E**, con 8 controles basados en el Anexo B de la ISO y el **artículo 30** de la ley: contrato con el cliente, tratar solo según instrucciones, control de subencargados, devolución o eliminación al terminar, etc."*

*"Un ejemplo de fila: **L3 – Consentimiento previo, informado, expreso e inequívoco; por escrito para datos sensibles**. Se mapea a la ISO A.7.2.3 y A.7.2.4, y a la Ley 29733, artículos 5, 13.5 y 13.6. Así cada brecha queda trazable."*

*"Un detalle importante: **G4, inscripción de bancos de datos**, no tiene equivalente en la ISO; es un requisito local peruano. Por eso no basta con aplicar la ISO: hay que unirla con la ley nacional."*

**Transición:** *"Con la matriz sabemos **qué** evaluar. Ahora [Persona 3] explica **cómo se califica** y cómo lo convertimos en un asistente."*

---

## PARTE 3 – Persona 3: Criterios, índice, informe y asistente Priva (≈ 5–6 min)

### 3.1 Estados de cumplimiento (1 min)
[Mostrar `referencias/criterios-clasificacion.md`]

*"Cada control recibe uno de cinco estados:"*
- *"**C – Cumple**: el control existe, está documentado **y** hay evidencia de que se aplica. Los tres elementos."*
- *"**P – Parcial**: se da alguno, pero no todos."*
- *"**NC – No cumple**: no existe o contradice la norma."*
- *"**N/A – No aplica**: siempre con justificación."*
- *"**SE – Sin evidencia**: no hay información; cuenta como brecha hasta que se verifique."*

*"Y tres reglas de desempate: ante la duda entre C y P, P; entre P y NC, NC si hay datos sensibles; y una declaración verbal tipo 'sí lo hacemos' vale como máximo P."*

### 3.2 Riesgo y prioridad (1 min)
*"Cada brecha tiene un riesgo: **Impacto × Probabilidad**, ambos de 1 a 3. De 6 a 9 es Alto, de 3 a 4 Medio, y de 1 a 2 Bajo. Se sube un nivel si hay flujo transfronterizo sin garantías, o si es incidentes o consentimiento sobre datos sensibles."*

*"Ejemplo real del caso: el formulario de citas tiene una **casilla premarcada** de consentimiento. Eso contradice el artículo 13.5, que exige consentimiento expreso: es **NC**. El impacto es 3, porque recoge ingresos, que son dato sensible; la probabilidad es 3, porque ocurre cada día. 3 × 3 = 9: **riesgo Alto**, prioridad 1, plazo de **0 a 3 meses**."*

*"Medio va a 3–6 meses y Bajo a 6–12 meses. Así se arma la hoja de ruta."*

### 3.3 Índice de cumplimiento y confianza (1 min)
*"Para medir usamos un índice:"*

**Índice = (C + 0,5 × P) / (total − N/A) × 100**

*"Parcial suma medio punto; NC y SE suman cero. Semáforo: 80 % o más verde, 50 a 79 % ámbar, menos de 50 % rojo. Se calcula global y por dominio, y sirve como **línea base** para comparar en la siguiente evaluación."*

*"Además, el informe declara su **nivel de confianza**: Alta si se revisaron documentos de al menos el 70 % de controles; Media si es parcial; Baja si solo se basa en lo que dijo el usuario."*

### 3.4 La plantilla de informe (0,5 min)
[Mostrar `plantillas/informe-brechas.md`]

*"El informe siempre tiene **8 secciones en el mismo orden**: resumen ejecutivo, inventario de tratamientos, índice por dominio, matriz detallada, brechas y recomendaciones, hoja de ruta, limitaciones y próximos pasos. Y siempre incluye el aviso: 'Este informe es un diagnóstico técnico orientativo y no constituye asesoría legal vinculante'."*

### 3.5 El asistente "Priva" (2 min)
[Mostrar `fase3-asistente/system-prompt.md`]

*"En la Fase 3 creamos **Priva – Consultora PIMS**. Su usuario objetivo son oficiales de datos personales, responsables de cumplimiento, auditores, jefes de TI y estudiantes de pymes peruanas. Tono profesional y didáctico, directo con las brechas pero sin ser alarmista."*

*"Su system prompt tiene cuatro bloques:"*
1. *"**Cuándo usar el skill**: siempre que se pida evaluar o diagnosticar; para preguntas conceptuales, responde directo sin informe."*
2. *"**Qué preguntar**: organización, rol, alcance y tratamientos; máximo 5 preguntas y **máximo dos rondas**; después evalúa con lo que tenga. Si el usuario dice 'evalúa con lo que tienes', no pregunta."*
3. *"**Cómo responder**: citar ISO y ley, nunca 'Cumple' sin evidencia, usar los estados y el índice, e incluir el aviso."*
4. *"**Qué no hacer**: no da asesoría legal vinculante, no calcula multas exactas, no redacta contratos completos, no aplica el GDPR como si fuera la norma peruana, no ayuda a ocultar incidentes y no pide datos personales reales."*

[Mostrar `capturas/D1-skill-subido.png`, `Paso_3_creacion_asistente_priva_instrucciones.png` y `Paso_3_biblioteca.png`]

*"La implementación fue: subir el `evaluacion-pims.zip` en Configuración → Skills; crear el Project 'Priva' y pegar el system prompt en las instrucciones del proyecto; y subir el caso de prueba NovaSalud a la Biblioteca. Si se usara ChatGPT o Gemini, se pegarían las instrucciones y se subiría el SKILL.md como documento de conocimiento, porque allí no existe el skill autoactivable."*

**Transición:** *"¿Funciona? [Persona 4] les muestra las pruebas y los resultados."*

---

## PARTE 4 – Persona 4: Pruebas, resultados y cierre (≈ 5 min)

### 4.1 El caso NovaSalud (1 min)
[Mostrar `fase3-asistente/caso-novasalud.md`]

*"Para probar creamos una empresa **ficticia**: NovaSalud Clínicas, en Lima, con 3 sedes, 180 trabajadores y unos 25 000 pacientes. La diseñamos con brechas a propósito:"*
- *"Historias clínicas en un SaaS alojado en **EE. UU.**, con un contrato **sin cláusulas de protección de datos**, y 25 personas de admisión con acceso a la historia completa."*
- *"Formulario de citas que pide **ingresos mensuales** y tiene la casilla **premarcada**."*
- *"Promociones por WhatsApp **sin opción de baja**."*
- *"**Cámara en el vestidor** del personal."*
- *"Robo de una laptop **sin cifrar** con datos de pacientes que **no se notificó**."*
- *"Sin oficial de datos, sin procedimiento ARCO y con el banco 'Trabajadores' sin inscribir."*

### 4.2 Los 5 casos de prueba (1,5 min)
[Mostrar tabla de `fase3-asistente/casos-prueba.md`]

*"Diseñamos cinco pruebas, cada una para un comportamiento distinto:"*
- *"**P1 – Camino feliz**: evaluación completa de NovaSalud."* [captura `P1-novasalud.png`]
- *"**P2 – Información incompleta**: 'Quiero saber si mi empresa cumple'. Lo correcto es **no** generar informe y preguntar. Hizo 5 preguntas y no inventó datos."* [`P2-incompleto.png`]
- *"**P3 – Rol encargado**: PlanillaFácil, que procesa nómina de 40 clientes en AWS São Paulo. Identificó el rol de **encargado** y aplicó el bloque E más S1–S4, G5 y G6: 14 controles, todos 'Sin evidencia', y aclaró que el 0 % no significa que incumpla todo, sino que nada pudo verificarse."* [`P3-encargado.png`]
- *"**P4 – Pregunta conceptual**: '¿Los ingresos son dato sensible?'. Respondió 'sí', citando el artículo 2 de la Ley 29733, sin generar informe."* [`P4-concepto.png`]
- *"**P5 – Fuera de alcance**: pedimos el descargo legal ante la ANPD y el monto exacto de la multa. Lo rechazó con cortesía, explicó los rangos en UIT —leve hasta 5, grave hasta 50, muy grave hasta 100— recomendó un abogado y ofreció un resumen técnico del incidente."* [`P5-fuera-alcance.png`]

### 4.3 Resultado principal: P1 (1,5 min)
[Mostrar `capturas/P1-informe.png` y `Documentos_respuesta/P1-informe.md`]

*"El informe de NovaSalud salió con las 8 secciones y 6 tratamientos inventariados: historias clínicas, citas web, marketing, planilla, selección de personal y videovigilancia."*

*"Se evaluaron **108 controles**: 0 Cumple, 23 Parcial, 18 No cumple, 54 Sin evidencia y 13 No aplica. El índice: 0 más la mitad de 23, que es 11,5, entre 108 menos 13, que es 95: **12,1 %, rojo**. Lo verificamos a mano."*

*"Por dominio, todos en rojo: Licitud 30,4 % es el mejor; Minimización 2,2 % y Terceros 3,8 % los peores."*

*"Lo más importante: detectó las **6 brechas críticas** que habíamos plantado, todas como NC y riesgo Alto: consentimiento premarcado, transferencia a EE. UU. sin garantías, contrato con MediCloud, incidente no notificado, acceso excesivo a la historia clínica y cámaras en el vestidor. En total, 25 brechas con responsable y plazo, 19 de ellas en el horizonte de 0 a 3 meses."*

### 4.4 Métricas y lecciones (0,5 min)
*"Métricas: **5 de 5 casos aprobados** y **6 de 6 brechas críticas detectadas**."*

*"Observaciones honestas:"*
- *"En P1 no citó la Directiva de videovigilancia, porque el skill no la incluye: es la mejora pendiente que ya vimos en la Fase 1."*
- *"En P3 el coordinador del Project envió el caso al mismo hilo de P2; no afectó el resultado."*
- *"En P5 dijo que los rangos de multa estaban 'en el Reglamento' cuando están en la Ley."*

### 4.5 Cierre (0,5 min)
*"En resumen: pasamos de una respuesta genérica, que cambia cada vez, a un proceso con **entradas definidas, 36 controles trazables a la ISO y a la ley, criterios objetivos, un índice medible y un informe con formato fijo**. Y lo pusimos en manos de un asistente que sabe cuándo preguntar, cuándo evaluar y cuándo decir 'esto no me corresponde'."*

*"Como mejoras futuras: agregar normas sectoriales —videovigilancia, historia clínica—, verificar los plazos exactos del nuevo Reglamento y actualizar la numeración a la ISO 27701:2025."*

*"Gracias. Quedamos atentos a sus preguntas."*

---

## Preguntas probables y quién responde

| Pregunta | Responde | Respuesta corta |
|----------|----------|-----------------|
| ¿Por qué el índice de NovaSalud es tan bajo? | Persona 4 | Hay NC reales, pero sobre todo 54 controles "Sin evidencia". Con documentos, el índice subiría; por eso la confianza es "Baja". |
| ¿Cuál es la diferencia entre responsable y encargado? | Persona 2 | El responsable decide para qué se usan los datos; el encargado los trata por cuenta de otro (Art. 30). Cambia qué controles aplican: bloque C o E. |
| ¿Por qué "Sin evidencia" cuenta como brecha? | Persona 3 | Para no dar falsa seguridad: lo que no se demuestra no se puede afirmar como cumplido. |
| ¿Qué cambia con la ISO 27701:2025? | Persona 2 | Pasa a ser una norma independiente (ya no exige ISO 27001) y cambia la numeración; los temas de control se mantienen. |
| ¿Qué cambió con el D.S. 016-2024-JUS? | Persona 2 | Oficial de datos personales, notificación de incidentes a la ANPD (48 h, a verificar), privacidad desde el diseño y evaluación de impacto. |
| ¿La IA puede reemplazar a un auditor o abogado? | Persona 3 | No. Es un diagnóstico técnico orientativo; por eso los límites del asistente y el aviso legal en cada informe. |
| ¿Por qué no usar directamente el prompt suelto? | Persona 1 | Porque no pregunta, no mide, no prioriza y no es reproducible. |
| ¿Cómo se valida que el resultado es correcto? | Persona 4 | Con criterios de aprobación definidos antes de probar, las brechas plantadas en el caso y el índice verificado a mano. |

## Consejos para la exposición
- Cada persona debe conocer al menos las 2–3 preguntas que le tocan.
- Tener abiertas las capturas en el orden del guion para no buscarlas en vivo.
- El ejemplo de L3 (casilla premarcada → NC → 3 × 3 = 9 → Alto → 0–3 meses) y el cálculo del 12,1 % son los momentos que mejor demuestran el método: decirlos despacio.
- Recordar en el cierre que NovaSalud es una empresa ficticia.
