# Entregables — Grupo B6: Acciones Correctivas (UNSA)

| # | Entregable | Archivo | Cómo se regenera |
|---|---|---|---|
| 1 | Documentos y registros con los que trabaja el agente, llenados con información sintética de la UNSA | `1_Documentos_y_registros_GB6_Acciones_Correctivas_UNSA.zip` | `python agente-pims/scripts/preparar_docs_para_modelo.py` |
| 2 | Diagrama de arquitectura técnica del MAS (resaltado GB6) | `2_Arquitectura_tecnica_MAS_GB6_Acciones_Correctivas.jpg` | `python agente-pims/scripts/render_diagramas.py` |
| 3 | Estructura del proyecto (resaltado GB6) | `3_Estructura_del_proyecto_GB6_Acciones_Correctivas.jpg` | `python agente-pims/scripts/render_diagramas.py` |
| 4 | Capturas de las preguntas del grupo a su agente y sus respuestas | `4_Capturas_agente_GB6_Acciones_Correctivas.docx` | `cd agente-pims && python scripts/capturas_chat.py --preguntar --ciclo <id>` |

El ítem 4 se genera con el agente real (Gemini del `.env`): las respuestas no se redactan a mano.
