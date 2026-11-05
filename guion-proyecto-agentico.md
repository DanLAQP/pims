# Guion de exposición: Proyecto agéntico «Remedia»
## Agente de acciones correctivas PIMS (ISO/IEC 27701 + Ley N.° 29733)

**Duración:** 15 minutos + preguntas
**Estructura:** los cuatro criterios de la fase (Diseño de agente → Orquestación y automatización → Proyecto agéntico → Resultado)

| Bloque | Criterio | Tema | Tiempo |
|--------|----------|------|--------|
| 0 | — | Apertura: el problema y la cadena Priva → Remedia | 1 min |
| 1 | Diseño de agente | Objetivo, datos, contexto y herramientas | 3,5 min |
| 2 | Orquestación y automatización | Skills + agentes + flujos + validadores | 3,5 min |
| 3 | Proyecto agéntico | Arquitectura, tecnología, despliegue y normas que cubre | 3 min |
| 4 | Resultado | Demo en vivo: el agente operando de forma autónoma | 3 min |
| 5 | — | Cierre | 1 min |

> Las indicaciones entre corchetes **[ ]** son acciones (qué mostrar en pantalla). El texto en cursiva es lo que se dice. Si exponen varias personas, cada bloque puede ir a un expositor distinto.

---

## Antes de exponer (checklist)
- [ ] Docker encendido y `docker compose up -d` ejecutado. Abrir http://127.0.0.1:8000 e iniciar sesión.
- [ ] **Generar los planes del caso demo el día anterior**, porque el plan gratuito de Gemini tiene cuota diaria: en el ciclo de NovaSalud, pulsar «Generar planes con Remedia» y esperar a que termine.
- [ ] Dejar abiertas estas pestañas: (1) el ciclo de NovaSalud con planes, (2) su traza, (3) `docs/arquitectura.md` con los diagramas renderizados (vista previa de Markdown en VS Code), (4) `docs/cobertura-normativa.md`.
- [ ] Elegir un plan para la demo de seguimiento (idealmente el de accesos a la historia clínica) y tener a mano el texto de la evidencia que se va a pegar.
- [ ] Plan B: si falla la conexión o la cuota, mostrar los planes ya generados y la traza de una verificación hecha antes.

---

## 0. Apertura (1 min)
[Pantalla de inicio de Remedia]

*"En las fases anteriores construimos a **Priva**, que diagnostica el cumplimiento de privacidad de una organización frente a la ISO/IEC 27701 y la Ley 29733. Con el caso ficticio NovaSalud, Priva dejó un índice de 12,1 % y 25 brechas."*

*"Pero un diagnóstico no corrige nada. La ISO 27001, en su **cláusula 10.2**, que la 27701 hereda, exige que cada no conformidad se contenga, se analice su causa, se corrija y se **verifique que la corrección funcionó**. Eso es trabajo continuo, con muchos responsables y mucha evidencia, y es justo donde un agente aporta."*

*"Por eso esta fase es un **proyecto agéntico**: **Remedia**, un agente que convierte las brechas en planes de acción correctiva y les da seguimiento hasta verificar su eficacia. Lo vamos a presentar con los cuatro criterios: diseño, orquestación, proyecto y resultado."*

---

## 1. Diseño de agente (3,5 min)
[Mostrar `docs/arquitectura.md`, sección 1, tabla «Diseño del agente»]

### 1.1 Objetivo (30 s)
*"Lo primero fue definir un objetivo medible: **convertir las brechas de una evaluación en planes de acción correctiva trazables y llevar su seguimiento hasta verificar la eficacia**, cumpliendo la cláusula 10.2. No es 'ayudar con privacidad': es un resultado concreto que se puede verificar."*

### 1.2 Datos (45 s)
*"El agente trabaja con cuatro tipos de datos, que son las entradas del skill:"*
- *"**A1, las brechas:** la sección 5 del informe de Priva, con código, controles, hallazgo, riesgo y estado: No cumple, Parcial o Sin evidencia."*
- *"**A2, la organización y los roles** disponibles para asignar responsables."*
- *"**A3, la fecha de inicio**, de la que salen todas las fechas límite."*
- *"Y durante el seguimiento, **las evidencias y mediciones** que registran los responsables."*

*"Todo se guarda en una base de datos PostgreSQL, no en la memoria del chat."*

### 1.3 Contexto (45 s)
[Mostrar `skills/acciones-correctivas/SKILL.md`]

*"El contexto es el **skill `acciones-correctivas`** que construimos antes: sus seis pasos, sus criterios y su plantilla. El agente lo recibe como instrucciones de sistema."*

*"Agregamos una sección de **adaptación al entorno**: el agente opera solo, sin poder preguntar al usuario. Por eso, lo que no sabe no lo inventa: lo deja como hipótesis o como acción de verificación."*

### 1.4 Herramientas (1 min 30 s)
[Mostrar la fila «Herramientas» de la tabla]

*"Un agente es un modelo de lenguaje que puede **actuar** mediante herramientas. Remedia tiene dos agentes, cada uno con sus herramientas:"*

*"El **Planificador**:"*
- *"`listar_brechas` lee las brechas desde la base de datos."*
- *"`crear_plan` registra un plan con contención, porqués, acciones e indicador."*
- *"`ver_cobertura` le dice qué brechas le faltan y `finalizar_plan` cierra su trabajo."*

*"El **Verificador**:"*
- *"`ver_plan` lee el plan y el avance que reportó el responsable."*
- *"`dictaminar_acciones` acepta o rechaza cada evidencia."*
- *"`dictaminar_plan` decide si el plan está En curso, Cerrado, Eficaz o No eficaz."*
- *"`replantear_plan` rehace el análisis cuando el plan no funcionó."*

*"Y la decisión de diseño más importante: **el modelo propone y el código decide**. Cada herramienta valida las reglas antes de guardar. Si el agente pone 'error humano' como causa raíz, un plazo de 150 días para un riesgo alto o una contención de más de 7 días, la herramienta lo rechaza y le explica por qué. El agente corrige y reintenta."*

*"Lo mismo en el seguimiento: **no se acepta una acción sin evidencia, no se dictamina eficacia sin una medición del indicador y un replanteamiento no puede repetir la misma causa**. Así el agente es autónomo, pero no puede saltarse la norma."*

---

## 2. Orquestación y automatización (3,5 min)
[Mostrar el diagrama de orquestación de `docs/arquitectura.md`, sección 3]

### 2.1 Qué se coordina (45 s)
*"Orquestar es coordinar tres cosas:"*
- *"**Skills:** el conocimiento empaquetado, es decir, `acciones-correctivas` y, como ruta opcional, `evaluacion-pims`."*
- *"**Agentes:** el Planificador, el Verificador y, si no hay informe previo, un Evaluador."*
- *"**Flujos de trabajo:** el orden, las validaciones y qué pasa cuando algo falla."*

*"Quien coordina es el **orquestador**, un componente en código que llama a los agentes y revisa su trabajo."*

### 2.2 Flujo 1: Planificación, cláusula 10.2 a–c (1 min)
[Señalar el bloque «Flujo 1» del diagrama]

*"El flujo 1 empieza cuando se importan las brechas. Una persona revisa su estado y pulsa un botón. A partir de ahí todo es automático:"*
1. *"El Planificador lee las brechas, las **agrupa por causa raíz común** y crea los planes en orden de riesgo."*
2. *"Al terminar, un **validador en código** revisa la cobertura: ¿cada brecha No cumple o Parcial tiene un plan correctivo? ¿Cada Sin evidencia tiene un plan de verificación?"*
3. *"Si falta algo, el orquestador **le devuelve la lista al agente** para que la complete. Es un bucle de retroalimentación."*
4. *"Si después de los reintentos sigue faltando, el orquestador aplica una **salida segura**: crea un plan de verificación automático. Nunca queda una brecha sin tratar."*

### 2.3 Flujo 2: Seguimiento, cláusula 10.2 d–e (1 min)
[Señalar el bloque «Flujo 2» y el diagrama de estados, sección 6]

*"El flujo 2 es el que hace que esto sea una gestión continua y no un documento. Cada vez que un responsable registra un avance, el orquestador despierta al **Verificador**:"*
- *"Revisa la evidencia de cada acción."*
- *"Dictamina el estado del plan."*
- *"Si la medición no alcanza la meta, marca el plan **No eficaz** y lo **replantea**: nueva causa raíz, nuevas acciones y versión 2 del plan, conservando el historial."*

*"Ese es el ciclo que pide la norma: actuar, verificar y, si no funcionó, volver a analizar."*

### 2.4 Automatización y robustez (45 s)
*"Algunos detalles que hacen que funcione sin supervisión:"*
- *"Los agentes corren **en segundo plano** y la página se actualiza sola."*
- *"Si el proveedor del modelo se satura o se agota la cuota, el motor **reintenta** con espera y, si no puede seguir, el ciclo se **reanuda** después sin duplicar planes."*
- *"Cada llamada al modelo y cada herramienta queda en una **traza auditable**: información documentada de la cláusula 7.5."*

---

## 3. Proyecto agéntico (3 min)
[Mostrar el diagrama de despliegue, sección 2]

### 3.1 La solución integrada (1 min)
*"Todo esto está integrado en una aplicación web real:"*
- *"**Flask** en Python para la web y la API."*
- *"**PostgreSQL** como base de datos."*
- *"**Docker Compose** para empaquetarla y desplegarla en un VPS, con **Caddy** para HTTPS automático."*
- *"Y el modelo de lenguaje es **intercambiable**: usamos **Gemini en su plan gratuito**, pero con una línea de configuración funciona con Claude o con un modelo local con Ollama."*

*"Lo de Ollama no es un detalle menor: con un modelo local los datos no salen del país, lo que evita el **flujo transfronterizo** del artículo 15 de la Ley 29733."*

### 3.2 El problema que resuelve (1 min)
[Mostrar `docs/cobertura-normativa.md`, tabla del Nivel 1]

*"El problema concreto es cumplir la **cláusula 10.2**. Esta tabla muestra cada literal y dónde lo cumple el agente:"*
- *"**a) Contención:** obligatoria y en 7 días o menos, con su indicador de contención a tiempo."*
- *"**b) Causa:** 5 porqués y una categoría; las causas inválidas se rechazan."*
- *"**c) Acciones:** con un solo responsable y plazos según el riesgo."*
- *"**d) Eficacia:** la dictamina el verificador con evidencia y medición."*
- *"**e) Cambios:** el replanteamiento con versión 2."*
- *"**f y g) Registros:** la base de datos y la traza."*

*"Además, cada plan cita la cláusula de la ISO 27701 y el artículo de la Ley 29733 de los controles que corrige."*

### 3.3 La aplicación también cumple lo que exige (1 min)
[Mostrar la última tabla de `cobertura-normativa.md`]

*"Como es una herramienta de privacidad, aplicamos a la propia aplicación los controles que evalúa: login y protección CSRF, HTTPS, contenedor sin privilegios de administrador, base de datos sin puerto público, secretos fuera del repositorio y traza de eventos."*

*"Y la verificamos: hay **pruebas automáticas de extremo a extremo** que simulan al modelo y comprueban que las reglas se cumplen, sin gastar cuota de la API."*

---

## 4. Resultado: demo en vivo (3 min)
[Pestaña del ciclo de NovaSalud]

### 4.1 Entrada y planificación (1 min)
*"Este es el caso NovaSalud. Abajo están las **25 brechas importadas** del informe de Priva; tres quedaron como 'Sin evidencia' y recibirán un plan de verificación."*

[Subir al tablero]

*"Con un solo clic, el agente generó **[n] planes de acción**. El tablero muestra los indicadores del skill: avance, eficacia, vencidas, contención a tiempo y reincidencia. A la derecha, las causas raíz por categoría, y abajo el cronograma: la barra es el plazo, la marca azul la contención y el rombo la verificación de eficacia."*

[Abrir un plan, por ejemplo el de accesos a la historia clínica]

*"Cada plan tiene su contención, sus porqués, la causa raíz, las acciones con responsable y fecha, la evidencia esperada y el indicador con su meta. Todo lo generó el agente y lo validó el código."*

### 4.2 Seguimiento en vivo (1 min 30 s)
[En ese plan: «Registrar avance para el agente verificador»]

*"Ahora hago de responsable. Marco la contención como ejecutada y pego la evidencia de una acción, por ejemplo: 'Matriz de accesos por rol aprobada y firmada por la Dirección médica el 10/11'."*

[Enviar. La página se actualiza sola en unos segundos]

*"El verificador revisó la evidencia, aceptó la acción y como todavía quedan acciones abiertas dejó el plan **En curso**. Aquí está su dictamen fundamentado."*

[Si el tiempo lo permite: un segundo avance con una medición que no alcanza la meta]

*"Si registro una medición que no cumple la meta, el agente lo marca **No eficaz** y crea la **versión 2** con una nueva causa raíz."*

### 4.3 Trazabilidad (30 s)
[Pestaña «Traza de los agentes»]

*"Y todo es auditable: aquí se ve cada llamada al modelo, cada herramienta y cada validación. Si el agente intentó algo que la regla no permitía, también queda registrado el rechazo."*

*"Un aprendizaje honesto: cuando corrimos el diagnóstico completo con Gemini gratuito, evaluó los 108 controles y creó 8 planes, pero agotó la cuota diaria. Por eso el diseño final parte del informe de Priva: consume mucho menos y se puede **reanudar** si se corta."*

---

## 5. Cierre (1 min)
*"En resumen:"*
- *"**Diseño de agente:** un objetivo medible, datos estructurados, un skill como contexto y herramientas con reglas en código."*
- *"**Orquestación:** dos flujos automáticos coordinados, uno para planificar y otro para verificar, con validadores, reintentos y salidas seguras."*
- *"**Proyecto agéntico:** una aplicación web desplegable con Docker, con modelo intercambiable y que cumple lo que exige."*
- *"**Resultado:** un agente que opera de forma autónoma y cubre la cláusula 10.2 de principio a fin."*

*"Priva responde **¿dónde estamos?**; Remedia responde **¿cómo salimos de ahí y cómo sabemos que funcionó?** Cuando los planes sean eficaces, se vuelve a evaluar y empieza un nuevo ciclo de mejora continua."*

*"Recordamos que NovaSalud es una empresa ficticia y que los resultados son una propuesta técnica orientativa, no asesoría legal vinculante. Gracias."*

---

## Preguntas probables

| Pregunta | Respuesta corta |
|----------|-----------------|
| ¿Qué lo hace "agéntico" y no un simple chatbot? | El modelo decide qué herramientas usar y en qué orden, actúa sobre una base de datos, recibe la respuesta de cada herramienta y corrige sus errores hasta cumplir el objetivo, sin intervención humana. |
| ¿Y si la IA se equivoca? | Las reglas críticas las aplica el código, no el modelo: si el agente propone algo inválido, la herramienta lo rechaza. Además, la persona revisa las brechas antes de planificar y todo queda en la traza. |
| ¿Por qué dos agentes y no uno? | Son tareas distintas en momentos distintos: planificar ocurre una vez; verificar ocurre cada vez que hay un avance, semanas después. Separarlos mantiene cada agente con un contexto pequeño y una responsabilidad clara. |
| ¿Por qué Gemini y no Claude? | Por costo: Gemini tiene un plan gratuito. El motor es intercambiable; con una variable se usa Claude o un modelo local. |
| ¿Los datos salen del Perú? | Con Gemini o Claude, sí: es un flujo transfronterizo (Art. 15), por eso usamos un caso ficticio. Con Ollama local, no. |
| ¿Qué pasa si se corta a la mitad? | El ciclo queda en error con un mensaje claro y el botón «Reanudar con Remedia» continúa sin duplicar planes. |
| ¿Dónde está la "orquestación"? | En `orquestador.py`: define el orden de los agentes, valida su trabajo, les devuelve lo que falta y aplica salidas seguras. Los agentes no se llaman entre sí; el orquestador los coordina. |
| ¿Cómo se despliega? | `git clone`, crear el `.env` y `docker compose --profile https up -d --build` en el VPS. |

## Consejos
- Ensayar la demo de seguimiento con el texto de la evidencia preparado: es el momento que mejor muestra la autonomía.
- No ejecutar en vivo la generación completa de planes: tarda varios minutos y consume cuota. Llevarla hecha.
- Si la verificación en vivo tarda, avanzar a la traza y volver al plan al final.
