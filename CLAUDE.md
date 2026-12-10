# PIMS · Grupo B6 – Acciones Correctivas (UNSA)

Proyecto académico del Macro Grupo B: sistema multiagente para un SGPI bajo ISO/IEC 27701:2025 y la Ley N.° 29733
(D.S. 016-2024-JUS). Este repositorio es el del **Grupo B6 (Acciones Correctivas)**: el agente **Remedia** convierte
no conformidades en planes CAPA, verifica su eficacia (cl. 10.2, control A.3.16) y responde consultas en un chat.
Caso de trabajo: **Universidad Nacional de San Agustín de Arequipa (UNSA)**, con información sintética.

## Estructura
- `agente-pims/` — aplicación Remedia (Flask + PostgreSQL + Docker). Agentes en `app/agentes/`:
  `orquestador.py` (flujos y validadores), `herramientas.py` (planificador, verificador, evaluador),
  `chat.py` (Consultor CAPA), `motor.py` (Claude) y `motor_compat.py` (Gemini/OpenAI-compatible).
  Reglas deterministas en `app/calculos.py`; base documental del chat en `app/conocimiento.py`.
- `docs/docs_para_modelo/` — documentos y registros con los que trabaja el agente (originales GB6, entradas de NC de
  otros grupos, registros sintéticos llenados) + `texto/` (lo que indexa el chat) + `datos/capas_unsa.json`.
  Se regenera con `python agente-pims/scripts/preparar_docs_para_modelo.py`.
- `docs/GestionDocumental/` — documentos de los 8 grupos (GB1–GB8). No editar: son la fuente.
- `acciones-correctivas/`, `evaluacion-pims/` — skills originales (copias en `agente-pims/skills/`).
- `entregables/` — los 4 entregables del grupo (zip, arquitectura .jpg, estructura .jpg, capturas .docx).

## Comandos (desde `agente-pims/`)
- Local: `.venv\Scripts\activate` · `flask --app wsgi run --debug` (SQLite `pims-dev.db`).
- Caso UNSA: botón «Cargar caso UNSA – GB6» o `flask --app wsgi demo-unsa`.
- Pruebas sin API: `python tests/test_chat_offline.py`, `test_remedia_offline.py`, `test_gemini_offline.py`,
  `test_flujo_offline.py`, `test_unsa_offline.py` (GB6-PRC-NC-01), `test_xlsx_offline.py` (exportes PIMS),
  `test_mcp_offline.py` (servidor MCP `mcp_gb6.py`, opcional: `requirements-mcp.txt`).
- Scripts y servidor MCP crean la app con `create_app(marcar_huerfanas=False)`: solo el arranque del servidor web
  marca como interrumpidos los flujos en curso.
- Poblar ciclos de ejemplo sin cuota: `python scripts/poblar_ciclos.py` lee `../para_poblar/` (exportes PIMS) y crea
  5 ciclos (AUD-2023-001 … AUD-2025-001 + incidentes GB4) con planes redactados por Claude que pasan por las
  herramientas y validadores reales; es idempotente. No importa AUD-2026-013 (= AUD-2026-004, ciclo #1).
- Pasar la SQLite de desarrollo a la PostgreSQL del servidor: `python scripts/migrar_bd.py --origen sqlite:///…`
  (conserva los id y ajusta las secuencias; con `--reemplazar` vacía el destino). Pasos en el README, paso 8.
- Corrida real UNSA (gasta cuota): `python scripts/corrida_unsa.py` → salidas en `scripts/salidas_remedia/`
  (luego `preparar_docs_para_modelo.py` las mete en la carpeta 7 del zip).
- Docker: `docker compose up -d --build` (monta `../docs/docs_para_modelo` en solo lectura).
- Capturas del entregable 4: `python scripts/capturas_chat.py --preguntar --ciclo <id>` (usa el LLM del `.env`).

## Procedimiento GB6-PRC-NC-01 (ciclos con `procedimiento="GB6-PRC-NC-01"`)
- `calculos.validar_plan_datos` exige presupuesto_soles por acción, `nc_similares` (paso 3) y `cambios_sgpi` (paso 8).
- Códigos de plan con prefijo (`CAPA-26-004-R01`; R = generado por Remedia, no choca con la bitácora 01–18).
- Semáforo `calculos.rag_plan` y escalamiento a Rectorado (`orquestador.revisar_escalamientos`) son reglas en código.
- Entrada A1 también desde los .xlsx exportados del PIMS (`app/importador_xlsx.py`): auditorías GB3 (M/N/O →
  NC Alto / NC Medio / P Bajo) e incidentes GB4; nunca se leen datos del representante ni correos.

## Reglas del proyecto
- **El modelo propone, el código decide**: toda regla de la cl. 10.2 se valida en las herramientas, no en el prompt.
- Las cifras del chat salen de `consultar_capas`, nunca del modelo.
- Producción usa **Gemini** (`LLM_PROVIDER=gemini`); el desarrollo y las primeras pruebas se hacen con Claude Code y
  las pruebas offline, para no consumir la cuota gratuita.
- Datos sintéticos únicamente; nunca cargar datos personales reales de titulares.
- Español en código, interfaz y documentos.
