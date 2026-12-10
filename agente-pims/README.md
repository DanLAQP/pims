# Remedia: agente de acciones correctivas del SGPI de la UNSA

**Grupo B6 · Macro Grupo B.** Remedia es una aplicación web multiagente que convierte las no conformidades del SGPI de
la Universidad Nacional de San Agustín de Arequipa en **planes de acción correctiva (CAPA)**. Después da seguimiento a
cada plan hasta **verificar su eficacia**, como exige la **cláusula 10.2** de la ISO/IEC 27701:2025 (control A.3.16),
siguiendo el procedimiento interno **GB6-PRC-NC-01**. Incluye un **chat** para consultar no conformidades, CAPAs,
causas raíz y escalamientos.

- **Tecnología:** Python 3.12 · Flask 3 · SQLAlchemy 2 · PostgreSQL 16 (SQLite en desarrollo) · Docker · Nginx.
- **Modelo de lenguaje:** Google Gemini por defecto. Es intercambiable por Claude o por cualquier API compatible con
  OpenAI (Groq, OpenRouter, Ollama local).
- **Datos:** caso sintético de la UNSA; nunca datos personales reales de titulares.

---

## 1. Qué problema resuelve

Cuando una auditoría (GB3) o un incidente (GB4) revela que algo no cumple la norma, la cláusula 10.2 obliga a:
(a) reaccionar y contener, (b) analizar la causa raíz, (c) implementar acciones, (d) revisar su eficacia y
(e) actualizar el sistema de gestión. Con hojas de cálculo esto suele fallar de tres maneras:
- las causas se registran como «error humano»;
- los planes vencen sin que nadie lo note;
- el mismo problema reaparece al año siguiente.

Remedia automatiza ese ciclo con agentes que redactan y verifican. Las reglas no las decide el modelo: las hace cumplir
el código.

## 2. Cómo funciona

### 2.1 Agentes

| Agente | Qué hace | Cuándo se ejecuta |
|---|---|---|
| **Planificador** | Agrupa los hallazgos por causa raíz y crea los planes `CAPA-…-R01, R02…`. Cada plan lleva contención (≤ 7 días), 3 a 5 porqués, 1 a 4 acciones con un responsable, plazo y presupuesto en soles, e indicador y meta de eficacia. Antes de crear cada plan busca NC similares en la bitácora y en ciclos anteriores para marcar reincidencias. | Al pulsar **Generar planes con Remedia** en un ciclo |
| **Verificador** | Revisa el avance que registra el responsable: acepta o rechaza la evidencia de cada acción y dictamina el plan como **En curso, Cerrada, Eficaz o No eficaz**. Si no fue eficaz, replantea la causa raíz y crea una nueva versión del plan. | Al registrar un seguimiento en un plan |
| **Consultor CAPA** (chat) | Responde preguntas en lenguaje natural con base en los documentos y registros del GB6 y en los planes de cualquier ciclo. Cita sus fuentes y muestra las herramientas que usó. | En la página **Chat CAPA** |
| **Evaluador (Priva)** · opcional | Ejecuta una autoevaluación PIMS de 36 controles y genera las brechas para que Remedia las planifique. Es una herramienta complementaria. | Desde «Herramientas complementarias» |
| **Orquestador** (código, no LLM) | Coordina las fases, valida la cobertura, calcula el semáforo, escala los planes en ROJO y registra la traza. | Siempre |

### 2.2 «El modelo propone, el código decide»
Cada herramienta que usa el agente valida sus datos en código (`app/calculos.py`). Si algo no cumple, devuelve un
error y el agente debe corregirlo. Ejemplos:
- La causa raíz no puede ser «error humano», «falta de presupuesto» ni «falta de recursos».
- Los plazos dependen del riesgo (Alto ≤ 90 días, Medio ≤ 180, Bajo ≤ 365) y cada acción tiene **un solo** responsable.
- No se acepta una acción sin evidencia ni se dictamina eficacia sin una medición del indicador.
- Un replanteamiento no puede repetir la causa raíz que ya falló.
- **GB6-PRC-NC-01:** se exigen el presupuesto por acción (paso 4), la revisión de NC similares y reincidencias (paso 3)
  y los documentos del SGPI que se actualizan (paso 8).
- El **semáforo RAG** se calcula en código: VERDE si el plan es eficaz; ROJO si no fue eficaz, está vencido, tuvo la
  contención fuera de plazo o la verificación de eficacia venció; ÁMBAR en los demás casos. Todo plan ROJO se
  **escala a Rectorado** (paso 7) con una comunicación descargable.
- Las cifras del chat (cuántas CAPAs están vencidas, qué presupuesto comprometen…) salen de herramientas que
  cuentan en la base de datos, nunca del modelo.

Cada decisión de los agentes y del código queda en una **traza auditable** por ciclo.

### 2.3 Entradas y memoria
- **Reportes del sistema PIMS (.xlsx):** auditorías del GB3 (M → NC Alto, N → NC Medio, O → Observación Bajo) e
  incidentes del GB4; por defecto solo los que involucran datos personales. **Nunca se leen los datos del representante
  ni los correos.** Cada reporte crea un ciclo, y si sus hallazgos ya se importaron, no se duplica.
- **Informe de auditoría en Markdown:** por ejemplo, la sección de hallazgos del informe GB3-INF-AUD-01.
- **Memoria entre ciclos:** al planificar, la herramienta `buscar_nc_similares` devuelve los planes de ciclos anteriores
  que tratan el mismo tema. Así el agente marca reincidencias, por ejemplo «CAPA-23-001-R03 fue eficaz solo en Arequipa».
- **Persistencia:** ciclos, hallazgos, planes, seguimientos, traza y conversaciones del chat quedan en la base de datos.

### 2.4 Base documental del chat
El chat indexa los 33 documentos de `docs/docs_para_modelo/` (911 fragmentos):
- procedimiento y registros del GB6;
- informes y registros de otros grupos;
- registros sintéticos llenados, como la bitácora con 18 CAPAs y el informe de eficacia;
- exportes del sistema PIMS.

Antes de indexarlos se eliminan los correos y los datos del representante. Para regenerarla:
`python scripts/preparar_docs_para_modelo.py`.

## 3. Uso de la aplicación

1. **Ingreso:** usuario `ADMIN_USER` y contraseña `ADMIN_PASSWORD` del `.env`.
2. **UNSA · Ciclos** (página de inicio): lista los ciclos con su origen, estado, número de planes y semáforo. Desde aquí
   se crea un ciclo nuevo:
   - **Importar reporte .xlsx del sistema PIMS:** se elige la auditoría (o se cargan los incidentes); la casilla
     «Aplicar procedimiento GB6-PRC-NC-01» viene marcada;
   - o **Nuevo ciclo con la auditoría AUD-2026-004**, que es el caso base.
3. **Ciclo:** se revisa el estado de cada hallazgo (NC, P u observación) y se pulsa **Generar planes con Remedia**.
   La página se actualiza sola mientras el agente trabaja. El ciclo muestra:
   - indicadores ROJO / ÁMBAR / VERDE, presupuesto comprometido y planes escalados;
   - los 8 pasos de GB6-PRC-NC-01;
   - el cronograma y la causa raíz por categoría;
   - cada plan con su semáforo, acciones, NC similares, reincidencia y cambios al SGPI.
4. **Seguimiento:** en cada plan, **Registrar avance para el agente verificador** (contención ejecutada, evidencia por
   acción, medición del indicador). El verificador dictamina y el semáforo se actualiza.
5. **Escalamiento:** **Revisar semáforo y escalar ROJO a Rectorado** marca los planes en ROJO y genera la comunicación
   (`/ciclos/<id>/escalamiento.html` o `.md`).
6. **Descargas:** plan de acciones correctivas en HTML imprimible o Markdown (`/ciclos/<id>/plan.html|md`).
7. **Traza:** registro de cada llamada a herramientas, validación, fase y escalamiento del ciclo.
8. **Chat CAPA:**
   - Elija un ciclo o **Todos los ciclos (sin vincular uno)** y pregunte, por ejemplo: «¿Qué reincidencias detectó este
     ciclo y de qué CAPAs anteriores vienen?».
   - Las conversaciones se guardan y se exportan en JSON.
   - Si una respuesta falla (por ejemplo, por la cuota del modelo), el botón **Reintentar** repite la misma pregunta.
9. **Si un proceso se corta** (cuota agotada, reinicio del servidor):
   - planes: **Reanudar con Remedia** continúa sin duplicar los ya creados;
   - chat: **Reintentar**;
   - seguimiento: se vuelve a registrar.

Otras páginas: **Matriz de controles** (36 controles de la autoevaluación) y **Arquitectura** (diagramas del MAS y de la
estructura del proyecto).

## 4. Estructura del código

```
agente-pims/
├── app/
│   ├── agentes/
│   │   ├── orquestador.py     flujos de planificación y verificación, validadores, escalamiento a Rectorado
│   │   ├── herramientas.py    herramientas del planificador, verificador y evaluador (validan en código)
│   │   ├── chat.py            Consultor CAPA y sus herramientas (documentos, bitácora, estado de ciclos)
│   │   ├── motor_compat.py    motor para Gemini / APIs compatibles con OpenAI (reintentos ante 429/503)
│   │   └── motor.py           motor para Claude (Anthropic)
│   ├── calculos.py            reglas deterministas: plazos, causas, semáforo RAG, presupuesto, tablero
│   ├── importador.py          importa hallazgos desde un informe Markdown
│   ├── importador_xlsx.py     importa auditorías (GB3) e incidentes (GB4) desde los exportes .xlsx del PIMS
│   ├── conocimiento.py        índice de la base documental del chat y consultas a la bitácora CAPA
│   ├── informe.py             plan de acciones correctivas y comunicación de escalamiento (Markdown/HTML)
│   ├── models.py              modelo de datos · migraciones.py agrega columnas sin perder datos
│   ├── routes.py              interfaz web y API JSON · templates/ · static/
│   └── cli.py · config.py     comandos de consola y configuración por variables de entorno
├── skills/                    skills acciones-correctivas y evaluacion-pims (criterios del agente)
├── scripts/                   preparación de documentos, diagramas, capturas, poblado y migración de la base
├── tests/                     7 suites de extremo a extremo que no consumen la API
├── mcp_gb6.py                 servidor MCP opcional para que otros grupos consulten al GB6
├── deploy/nginx/remedia.conf  configuración de Nginx (HTTPS) para el VPS
└── Dockerfile · docker-compose.yml · requirements.txt · .env.example
```

Más detalle: [docs/arquitectura.md](docs/arquitectura.md) y [docs/cobertura-normativa.md](docs/cobertura-normativa.md).

## 5. Instalación y ejecución

### 5.1 Local (SQLite)
```bash
python -m venv .venv
.venv\Scripts\activate                 # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                 # complete GEMINI_API_KEY, SECRET_KEY y ADMIN_PASSWORD
flask --app wsgi run --debug           # http://127.0.0.1:5000
```
La base `pims-dev.db` se crea sola. Para cargar ciclos de ejemplo **sin gastar cuota del modelo**:
```bash
flask --app wsgi demo-unsa             # ciclo base AUD-2026-004 (8 hallazgos, sin planes)
python scripts/poblar_ciclos.py        # 5 ciclos históricos con 20 planes, seguimientos y dictámenes
```
`poblar_ciclos.py` lee los exportes de `../para_poblar/`. Los planes los redactó Claude durante el desarrollo, pero se
registran con las mismas herramientas del agente, así que el código los valida igual que si los hubiera generado
Gemini. Si los ciclos ya existen, no los crea de nuevo.

### 5.2 Docker
```bash
cp .env.example .env                   # contraseñas fuertes y GEMINI_API_KEY
docker compose up -d --build           # web en http://127.0.0.1:8000 · PostgreSQL en la red interna
docker compose logs -f web
```
La base documental `../docs/docs_para_modelo` se monta en solo lectura: se actualiza sin reconstruir la imagen.

### 5.3 Despliegue en un VPS
1. Instale Docker con el plugin compose y apunte el dominio (registro DNS `A`) a la IP del VPS.
2. Clone el repositorio y cree `agente-pims/.env` con `GEMINI_API_KEY`, `SECRET_KEY` aleatoria, `ADMIN_PASSWORD`,
   `POSTGRES_PASSWORD` y `SESSION_COOKIE_SECURE=true`.
3. `docker compose up -d --build`. La app queda en `127.0.0.1:8000`, sin exponerse a Internet.
4. Publíquela por HTTPS con el Nginx del VPS usando `deploy/nginx/remedia.conf`: cambie el dominio,
   `certbot --nginx -d su-dominio`, `nginx -t` y recargue. Abra solo los puertos 80 y 443 (`ufw allow 80,443/tcp`).
5. Respaldo: `docker compose exec db pg_dump -U pims pims > respaldo-$(date +%F).sql`.
6. Actualizar: `git pull && docker compose up -d --build`. Los datos se conservan en el volumen `pgdata`.
   Nunca use `docker compose down -v`, porque borra ese volumen.
7. Pasar la base de desarrollo al servidor (copia ciclos, planes y chats tal cual, sin usar el modelo):
   ```bash
   docker compose cp pims-dev.db web:/tmp/pims-dev.db
   docker compose exec web python scripts/migrar_bd.py --origen sqlite:////tmp/pims-dev.db
   ```
   Si el servidor ya tiene ciclos, el script se detiene. `--reemplazar` vacía primero la base del servidor;
   haga antes el respaldo del paso 5.

## 6. Configuración del modelo

1. Cree una clave gratuita en https://aistudio.google.com/apikey.
2. Péguela en `.env` → `GEMINI_API_KEY=...` (con `LLM_PROVIDER=gemini`).
3. Aplíquela con `docker compose up -d`. `restart` no basta, porque no relee el `.env`; no hace falta reconstruir.

**Qué consume cuota:**
- Generar planes.
- Dictaminar seguimientos.
- Cada pregunta del chat.
- La autoevaluación.

Ver ciclos, importar reportes, descargar documentos y escalar **no** consumen cuota. Ante un error 429 o 503 la app
reintenta sola (esperas de 30 a 120 s). Si la cuota se agota, el proceso se detiene con un mensaje claro y puede
retomarse con **Reanudar** o **Reintentar**.

| Variable | Por defecto | Descripción |
|---|---|---|
| `LLM_PROVIDER` | `gemini` | `gemini` · `anthropic` · `openai_compat` |
| `GEMINI_MODEL` | `gemini-3.5-flash` | Modelo de Gemini |
| `LLM_MIN_INTERVAL` | `6` | Segundos mínimos entre llamadas (súbalo si recibe muchos 429) |
| `LLM_REASONING_EFFORT` | `medium` | `minimal` · `low` · `medium` · `high` |
| `AGENT_MAX_TURNS` / `CHAT_MAX_TURNOS` | `60` / `12` | Máximo de iteraciones por ejecución del planificador y por pregunta del chat |
| `VALIDATION_RETRIES` | `2` | Veces que el orquestador devuelve al agente lo que le falta |
| `LLM_BASE_URL` / `LLM_API_KEY` / `LLM_MODEL` | — | Solo para `openai_compat` (Groq, OpenRouter, Ollama) |
| `ANTHROPIC_API_KEY` / `ANTHROPIC_MODEL` | — | Solo para `anthropic` |

## 7. Pruebas
Las 7 suites recorren la aplicación de extremo a extremo con un modelo simulado: **no consumen la API**.
```bash
python tests/test_remedia_offline.py   # planificación, verificación, no eficaz y replanteamiento
python tests/test_unsa_offline.py      # GB6-PRC-NC-01: presupuesto, pasos 3 y 8, semáforo, escalamiento, memoria
python tests/test_xlsx_offline.py      # importación de exportes PIMS, privacidad y duplicados
python tests/test_chat_offline.py      # chat: herramientas, fuentes, historial, errores y reintento
python tests/test_gemini_offline.py    # motor Gemini/OpenAI compatible
python tests/test_flujo_offline.py     # flujo con el agente evaluador
python tests/test_mcp_offline.py       # servidor MCP (requiere requirements-mcp.txt)
```

## 8. Scripts de apoyo

| Script | Para qué | ¿Usa el modelo? |
|---|---|---|
| `scripts/poblar_ciclos.py` | Crea los 5 ciclos históricos desde `../para_poblar/` | No |
| `scripts/migrar_bd.py` | Copia una base (p. ej. SQLite de desarrollo) a otra (PostgreSQL del servidor) | No |
| `scripts/preparar_docs_para_modelo.py` | Regenera `docs/docs_para_modelo` y el zip del entregable 1 | No |
| `scripts/render_diagramas.py` | Genera los JPG de arquitectura y estructura (entregables 2 y 3) | No |
| `scripts/capturas_chat.py --preguntar --ciclo N` | Hace preguntas al chat y arma el .docx del entregable 4 | Sí |
| `scripts/corrida_unsa.py` | Corrida real completa de AUD-2026-004 (planes, seguimiento y escalamiento) | Sí |
| `mcp_gb6.py` | Servidor MCP con 7 herramientas de solo datos para otros agentes del Macro Grupo B | No |

## 9. Privacidad y seguridad
- El contenido de las consultas se envía al proveedor del modelo, fuera del Perú. En el plan gratuito de Gemini,
  Google puede usarlo para mejorar sus productos. Por eso el proyecto trabaja solo con **datos sintéticos**: no
  cargue datos personales de titulares.
- Los importadores y la base documental descartan correos y datos del representante de los reportes.
- Acceso con usuario y contraseña, protección CSRF, cookies `HttpOnly`/`SameSite` (y `Secure` en producción), PostgreSQL
  sin puertos publicados y HTTPS con HSTS en Nginx. Detalle en [docs/cobertura-normativa.md](docs/cobertura-normativa.md).

> Diagnóstico técnico orientativo con fines académicos; no constituye asesoría legal vinculante.
