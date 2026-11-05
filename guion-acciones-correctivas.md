# Guion de exposición – Parte 5: Acciones correctivas (agente "Remedia")

**Duración sugerida:** 6–7 minutos + preguntas
**Ubicación:** después de la Parte 4 (resultados de Priva con NovaSalud)
**Expositor:** [Persona 5, o quien cierre la exposición]

| Bloque | Tema | Tiempo |
|--------|------|--------|
| 5.1 | Por qué hace falta un segundo agente | 1 min |
| 5.2 | El skill `acciones-correctivas`: entradas y 6 pasos | 2 min |
| 5.3 | Ejemplo completo de un plan (AC-02, accesos a la HC) | 1,5 min |
| 5.4 | Demo del panel web | 1,5 min |
| 5.5 | Cierre de la cadena Priva → Remedia | 0,5 min |

> Las indicaciones entre corchetes **[ ]** son acciones (qué mostrar en pantalla). El texto en cursiva es lo que se dice.

---

### 5.1 Por qué hace falta un segundo agente (1 min)
[Mostrar la sección 5 de `Documentos_respuesta/P1-informe.md`: tabla de 25 brechas]

*"Priva nos dejó un diagnóstico: índice de 12,1 % y 25 brechas con una recomendación cada una. Pero una recomendación como 'definir perfiles por rol' todavía no es un plan: no dice **por qué** pasó, **qué** se hace primero, **cómo** sabremos que se cerró ni **si funcionó**."*

*"La ISO 27001, en su **cláusula 10.2**, que la ISO 27701 hereda, exige justamente eso para cada no conformidad: reaccionar y contener, analizar la causa, implementar acciones, revisar su eficacia y guardar evidencia. Ese es el trabajo de nuestro segundo agente, **Remedia**."*

*"La idea es una cadena: **Priva diagnostica, Remedia corrige**. La salida de uno es la entrada del otro."*

### 5.2 El skill `acciones-correctivas` (2 min)
[Mostrar la carpeta `acciones-correctivas/` y `SKILL.md`]

*"El skill tiene la misma estructura que el de evaluación: `SKILL.md` con el procedimiento, una carpeta de referencias con los criterios y una plantilla de salida."*

*"Recibe cuatro entradas: **A1**, las brechas del informe de Priva; **A2**, la organización y los roles disponibles; **A3**, la fecha de inicio, y **A4**, las restricciones. La regla de oro se mantiene: **no inventar hechos**. Si la causa no se puede deducir, se escribe como **hipótesis a confirmar**."*

*"Y sigue seis pasos, cada uno ligado a un literal de la cláusula 10.2:"*
1. *"**Filtrar y agrupar.** Toma las NC y P. Las 'Sin evidencia' no reciben acción correctiva, sino una **acción de verificación**: primero hay que saber si el problema existe. Las brechas con la misma causa se agrupan en un solo plan."*
2. *"**Contención, literal a.** Si la brecha expone datos todos los días o toca datos sensibles, se detiene el daño en **7 días o menos**, aunque todavía no se haya resuelto la causa."*
3. *"**Causa raíz, literal b.** Usamos **5 porqués** y la clasificamos en una de seis categorías: Gobierno, Procedimiento, Personas, Tecnología, Proveedores o Documentación. Una regla importante: **'error humano' o 'falta de presupuesto' no valen como causa raíz**; hay que seguir preguntando hasta llegar a algo que la organización controla."*
4. *"**Acciones, literal c.** De una a cuatro acciones por plan, cada una con un entregable, **un solo responsable** y un plazo según el riesgo: Alto hasta 90 días, Medio hasta 180 y Bajo hasta 365."*
5. *"**Evidencia y eficacia, literal d.** Qué documento prueba que se hizo y, lo más importante, un **indicador con meta** que se mide entre 30 y 90 días después. Si no alcanza la meta, el plan se marca **No eficaz** y se reabre."*
6. *"**Generar el plan** con la plantilla fija: resumen, contenciones, planes, verificaciones y tablero de seguimiento."*

[Mostrar `referencias/criterios-acciones.md`, sección 3]

*"Cada plan pasa por cinco estados: Abierta, En curso, Cerrada, Eficaz o No eficaz. La diferencia clave es entre **Cerrada** y **Eficaz**: haber hecho la acción no significa que el problema desapareció."*

### 5.3 Ejemplo completo: AC-02, accesos a la historia clínica (1,5 min)
[En el panel, hacer clic en AC-02 y mostrar el detalle]

*"Veamos uno de punta a punta. La brecha B4 de Priva: 25 personas de admisión pueden leer la historia clínica completa. Control S1, riesgo Alto."*

- *"**Contención:** quitar al perfil de admisión la lectura de la historia clínica completa, en una semana."*
- *"**Porqués:** ¿Por qué admisión ve todo? Porque usa un perfil único con lectura total. ¿Por qué se configuró así? Porque al implantar MediCloud se priorizó la rapidez. ¿Por qué nadie lo revisó? Porque **no existe una matriz de accesos por rol** con un dueño que la apruebe."*
- *"**Causa raíz, categoría Tecnología:** el sistema se implantó sin matriz de accesos aprobada por la Dirección médica."*
- *"**Acciones:** la Dirección médica aprueba la matriz al día 30, TI configura los perfiles al día 45 y se instala una revisión trimestral al día 90."*
- *"**Evidencia:** matriz firmada, capturas de los perfiles y acta de la primera revisión."*
- *"**Eficacia:** indicador 'usuarios de admisión con acceso a datos clínicos', **meta cero**, medido con logs 30 días después del cierre."*

*"Fíjense en la diferencia: la recomendación de Priva era una línea. Aquí sabemos quién hace qué, para cuándo, con qué prueba y cómo comprobamos que funcionó."*

### 5.4 Demo del panel web (1,5 min)
[Abrir el panel Remedia en claude.ai]

*"Para ver el skill funcionando armamos un panel web."*

- *"**Arriba**, la cadena: Priva con el 12,1 % y Remedia con su resultado."*
- *"**Entrada:** las 25 brechas de NovaSalud ya cargadas. Se puede pegar la sección 5 de cualquier informe de Priva."*
- *"Con el botón **Ejecutar skill con Claude**, el panel envía las brechas en lotes de 5 y los planes aparecen a medida que se generan."* [Si hay tiempo, ejecutarlo; si no, mostrar el ejemplo precargado]
- *"**Indicadores:** las 25 brechas quedaron en **18 planes**: 15 de riesgo alto y 3 de riesgo medio. **7 requieren contención inmediata**, entre ellas la cámara del vestidor, el formulario de citas y las laptops sin cifrar."*
- *"**Causa raíz por categoría:** la más frecuente es **Documentación** (6 planes), seguida de **Procedimiento** (5). Es decir, NovaSalud no tiene un problema de tecnología: le faltan reglas escritas y procesos."*
- *"**Cronograma:** la barra es el plazo de cierre, la marca azul la contención y el rombo la verificación de eficacia."*
- *"**Dependencias:** varios planes dependen de AC-08, **designar al oficial de datos**. Sin dueño, nada avanza; por eso va primero."*
- *"Si cambio el estado de un plan a 'Eficaz' [cambiarlo en vivo], se actualizan el avance y la eficacia del tablero. Ese es el seguimiento que pide la cláusula 10."*

### 5.5 Cierre de la cadena (0,5 min)
*"En resumen: Priva responde **¿dónde estamos?** con un índice de 12,1 %. Remedia responde **¿cómo salimos de ahí?** con 18 planes trazables a la ISO y a la ley. Y cuando los planes se verifiquen como eficaces, se vuelve a ejecutar Priva para medir el nuevo índice. Ese es el ciclo de **mejora continua**: evaluar, corregir, verificar y volver a evaluar."*

*"Como en Priva, el plan incluye el aviso: es una propuesta técnica orientativa y no constituye asesoría legal vinculante. Y recordamos que NovaSalud es una empresa ficticia."*

---

## Preguntas probables

| Pregunta | Respuesta corta |
|----------|-----------------|
| ¿Qué diferencia hay entre corrección y acción correctiva? | La corrección (contención) detiene el daño ahora; la acción correctiva elimina la causa para que no se repita. La 10.2 pide ambas. |
| ¿Por qué "error humano" no es causa raíz? | Porque no se puede corregir. Hay que preguntar por qué el error fue posible: falta de procedimiento, de capacitación o de control. |
| ¿Por qué 25 brechas quedan en 18 planes? | Algunas comparten causa. Por ejemplo, el formulario premarcado (B6) y los datos excesivos (B7) vienen de que Marketing diseña formularios sin revisión de privacidad. |
| ¿Qué pasa con los 54 controles "Sin evidencia"? | No reciben acción correctiva sino de verificación: primero se recoge la evidencia y se reevalúa con Priva. |
| ¿Cómo se sabe si una acción fue eficaz? | Con el indicador y la meta definidos de antemano, medidos 30 a 90 días después del cierre. Si no se cumple, el plan se reabre. |
| ¿El plan de ejemplo lo hizo la IA? | El precargado se elaboró siguiendo el skill para mostrar el resultado esperado; el botón del panel lo genera en vivo con Claude. |

## Consejos
- Ensayar el ejemplo AC-02 en voz alta: es el que mejor muestra los seis pasos.
- Si la conexión falla, no ejecutar en vivo: el panel ya muestra el resultado precargado.
- Abrir el panel antes de empezar para no esperar la carga.
