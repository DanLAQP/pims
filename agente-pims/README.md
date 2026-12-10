# Remedia: agente de acciones correctivas PIMS (ISO/IEC 27701 + Ley N.° 29733)

Proyecto agéntico que **convierte las brechas de una evaluación de privacidad en planes de acción correctiva y les da seguimiento hasta verificar su eficacia**, como exige la **cláusula 10.2** de ISO/IEC 27001, heredada por ISO/IEC 27701. Es el paso siguiente al diagnóstico: **Priva diagnostica, Remedia corrige**.

Aplicación Flask + PostgreSQL + Docker. El modelo es intercambiable: **Google Gemini (plan gratuito, por defecto)**, Claude o cualquier API compatible con OpenAI (Groq, OpenRouter, Ollama local).

## Cómo funciona
1. **Entrada (A1):** se importan las brechas de la sección 5 del informe de evaluación (pegado o archivo .md). El importador reconoce controles múltiples, tratamientos, riesgo y estado (NC/P/SE). Una persona revisa el estado antes de planificar. *Opcional:* un agente evaluador (skill `evaluacion-pims`) puede generar las brechas.
2. **Agente Planificador** (skill `acciones-correctivas`, cl. 10.2 a–c): agrupa las brechas por causa raíz y crea los planes AC-01… con contención (≤ 7 días), 5 porqués y categoría, 1 a 4 acciones con un responsable y un plazo según el riesgo, evidencia de cierre e indicador de eficacia. Las brechas SE reciben planes de verificación.
3. **Agente Verificador** (cl. 10.2 d–e): cada vez que un responsable registra un avance (contención, evidencias, medición del indicador), el agente acepta o rechaza la evidencia de cada acción y dictamina **En curso, Cerrada, Eficaz o No eficaz**. Si el plan no fue eficaz, replantea la causa raíz y crea la **versión 2** del plan.
4. **Tablero** (§4 de los criterios): avance, eficacia, vencidas, contención a tiempo, reincidencia, causa raíz por categoría y cronograma.

**El modelo propone y el código decide.** Las reglas del skill y de la cláusula 10.2 se aplican en código dentro de cada herramienta:
- No hay causa "error humano" ni "falta de presupuesto".
- Los plazos dependen del riesgo y la contención va en ≤ 7 días.
- No se acepta una acción sin evidencia.
- No se dictamina eficacia sin medición.
- Un replanteamiento no puede repetir la misma causa raíz.

Un validador revisa que toda brecha tenga plan y, si falta algo, se lo devuelve al agente. Cada decisión queda en una traza auditable.

## Caso UNSA (Grupo B6) y chat Consultor CAPA
- **Caso UNSA:** botón «Cargar caso UNSA – GB6» (o `flask --app wsgi demo-unsa`). Importa los 8 hallazgos de la
  auditoría AUD-2026-004 (2 NC mayores, 3 menores, 3 observaciones) como brechas H-01…H-08. El análisis
  (planificación y verificación) se hace en la interfaz, igual que con NovaSalud.
- **Procedimiento GB6-PRC-NC-01** (se activa en el caso UNSA o con la casilla del importador .xlsx): el código exige
  presupuesto por acción (paso 4), revisión de NC similares y reincidencias con la herramienta `buscar_nc_similares`
  (paso 3) y cambios al SGPI (paso 8); numera los planes `CAPA-26-004-R01…`; calcula el semáforo RAG
  (VERDE eficaz · ÁMBAR en plazo · ROJO vencida, contención tardía o no eficaz) y escala a Rectorado todo plan en ROJO
  (paso 7), con su comunicación descargable en `/ciclos/<id>/escalamiento.html|md`.
- **Importar reportes .xlsx del PIMS** (página de la organización): auditorías de GB3 (una auditoría por ciclo;
  M → NC Alto, N → NC Medio, O → P Bajo) o incidentes de GB4 (por defecto, solo los que involucran datos personales).
  Del reporte de incidentes no se leen los datos del representante ni los correos.
  Cada reporte crea un ciclo; si sus hallazgos son idénticos a los de un ciclo existente no se duplica (salvo que se
  marque «Importar aunque ya exista»). Ciclos, planes, seguimientos, traza y chats quedan en la base de datos.
- **Memoria entre ciclos:** `buscar_nc_similares` (paso 3) también devuelve los planes de Remedia de ciclos
  anteriores, para marcar reincidencias; el chat consulta cualquier ciclo con `estado_remedia(ciclo=N)`.
- **Servidor MCP del GB6** (opcional, `mcp_gb6.py`): expone a otros agentes del Macro Grupo B las herramientas
  `consultar_capas`, `ver_hallazgos`, `buscar_documentos`, `leer_documento`, `buscar_nc_similares`, `estado_ciclo` y
  `revisar_escalamientos` por stdio. Instalar `pip install -r requirements-mcp.txt`; registrar en Claude Code con
  `claude mcp add remedia-gb6 -- .venv\Scripts\python.exe mcp_gb6.py`. No usa el LLM: solo datos y reglas.
- **Corrida real** (gasta cuota del LLM del `.env`): `python scripts/corrida_unsa.py` planifica AUD-2026-004, registra
  un seguimiento, revisa el semáforo y deja el plan y el escalamiento en `scripts/salidas_remedia/`.
- **Poblar más ciclos sin gastar cuota**: `python scripts/poblar_ciclos.py` toma los exportes de `../para_poblar/`
  (auditorías, incidentes y procesos del sistema PIMS) y crea 5 ciclos históricos de la UNSA: AUD-2023-001,
  AUD-2024-001, AUD-2024-002, AUD-2025-001 y los incidentes GB4 con datos personales. Son 20 planes con seguimientos
  y dictámenes. Los planes los redactó Claude en desarrollo, pero se registran con las herramientas del planificador
  y del verificador, así que el código valida cada uno igual que con Gemini. Si un ciclo ya existe, no se vuelve a
  crear. AUD-2026-013 no se importa porque repite los hallazgos de AUD-2026-004, que es el ciclo #1.
- **Chat Consultor CAPA** (`/chat`): preguntas libres sobre no conformidades, CAPAs, causa raíz, eficacia y
  escalamiento. Responde con base en `../docs/docs_para_modelo` (28 documentos y registros sintéticos de la UNSA) y,
  si se vincula un ciclo, en los planes vivos de Remedia. Cita el código de cada documento, muestra las herramientas
  usadas y no calcula cifras: las obtiene de `consultar_capas`. Las conversaciones quedan guardadas y se exportan en JSON.
- Herramientas del chat: `buscar_documentos`, `leer_documento`, `listar_documentos`, `consultar_capas`,
  `ver_hallazgos`, `estado_remedia`, `consultar_referencia`.
- Regenerar la base documental tras cambiar documentos: `python scripts/preparar_docs_para_modelo.py` (desde la raíz:
  `python agente-pims/scripts/preparar_docs_para_modelo.py`) y `flask --app wsgi recargar-conocimiento`.
  Requiere `pip install pymupdf python-docx openpyxl` (solo para preparar).
- Entregables: `python scripts/render_diagramas.py` (ítems 2 y 3, JPG) y
  `python scripts/capturas_chat.py --preguntar --ciclo <id>` (ítem 4, DOCX; usa el LLM del `.env`). Requieren
  `pip install pillow python-docx` y Chrome o Edge.

- Arquitectura y diagramas: [docs/arquitectura.md](docs/arquitectura.md)
- Cláusulas y controles que atiende: [docs/cobertura-normativa.md](docs/cobertura-normativa.md)

## Estructura
```
agente-pims/
├── app/
│   ├── agentes/        orquestador.py · motor.py (Claude) · motor_compat.py (Gemini/OpenAI) · herramientas.py
│   ├── templates/      ciclo.html (tablero, cronograma, planes, seguimiento) y demás vistas
│   ├── importador.py   lectura de la tabla de brechas del informe (entrada A1)
│   ├── calculos.py     reglas deterministas (plazos, causas, vencimientos, tablero)
│   ├── informe.py      plan de acciones correctivas (plantilla del skill)
│   ├── models.py       modelo de datos · migraciones.py (columnas nuevas sin perder datos)
│   ├── datos/          informe de Priva del caso NovaSalud (demo)
│   └── routes.py       web + API JSON
├── skills/             acciones-correctivas y evaluacion-pims (los skills originales)
├── tests/              pruebas de extremo a extremo sin consumir la API
├── docs/               arquitectura y cobertura normativa
├── Dockerfile · docker-compose.yml · deploy/nginx/remedia.conf · .env.example
```

## Ejecución local (sin Docker, con SQLite)
```bash
python -m venv .venv
.venv\Scripts\activate            # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env            # complete GEMINI_API_KEY, SECRET_KEY, ADMIN_PASSWORD
flask --app wsgi run --debug      # http://127.0.0.1:5000
```
Pruebas sin consumir la API: `python tests/test_remedia_offline.py` (flujo principal), `test_chat_offline.py` (caso UNSA y chat), `test_gemini_offline.py` y `test_flujo_offline.py` (ruta con evaluador)

Comandos CLI:
```bash
flask --app wsgi demo              # crea el caso ficticio NovaSalud
flask --app wsgi evaluar 1         # ejecuta el flujo agéntico completo en consola
flask --app wsgi sembrar-controles # recarga la matriz tras editar catalogo.py
```

## Ejecución con Docker (local o VPS)
```bash
cp .env.example .env               # complete los valores (contraseñas fuertes)
docker compose up -d --build       # web en http://127.0.0.1:8000
docker compose logs -f web
```

## Despliegue en el VPS
1. Instale Docker y el plugin compose en el VPS. Apunte un registro DNS `A` de su dominio a la IP del VPS.
2. Copie el proyecto (`git clone` o `scp -r agente-pims usuario@vps:~/`).
3. Cree `.env` con:
   - `ANTHROPIC_API_KEY`, `SECRET_KEY` (aleatoria), `ADMIN_PASSWORD` y `POSTGRES_PASSWORD` fuertes
   - `DOMAIN=pims.sudominio.com`
   - `SESSION_COOKIE_SECURE=true`
4. Levante los contenedores (la app queda en `127.0.0.1:8000`, sin exponerse):
   ```bash
   docker compose up -d --build
   ```
   Publíquela por HTTPS con el Nginx del VPS usando `deploy/nginx/remedia.conf` (instrucciones dentro del archivo:
   copiar a `sites-available`, cambiar el dominio, `certbot --nginx -d su-dominio`, `nginx -t` y recargar).
5. Abra solo los puertos 80/443 en el firewall (`ufw allow 80,443/tcp`). La app (8000) queda en 127.0.0.1 y PostgreSQL no se publica.
6. Respaldo de la base de datos:
   ```bash
   docker compose exec db pg_dump -U pims pims > respaldo-$(date +%F).sql
   ```
7. Actualizar a una nueva versión: `git pull && docker compose up -d --build`
8. Llevar los datos de desarrollo al servidor. La SQLite local (`pims-dev.db`) no va en git; contiene los 6 ciclos
   UNSA, entre ellos el #1 planificado con Gemini. Para copiarla a la PostgreSQL del servidor, sin usar el LLM:
   ```bash
   scp pims-dev.db usuario@vps:~/PIMS/agente-pims/            # desde su PC
   docker compose cp pims-dev.db web:/tmp/pims-dev.db           # en el VPS
   docker compose exec web python scripts/migrar_bd.py --origen sqlite:////tmp/pims-dev.db
   ```
   Si el servidor ya tiene ciclos, el script se niega a sobrescribirlos. Para vaciar la base del servidor y copiar,
   agregue `--reemplazar` después de hacer el respaldo del paso 6.


## Uso
1. Ingrese con `ADMIN_USER` / `ADMIN_PASSWORD`.
2. Pulse **Cargar caso demo NovaSalud**: crea la organización ficticia con las **25 brechas del informe de Priva** ya importadas. Para otra organización, créela e importe la sección 5 de su informe.
3. Revise el estado de cada brecha (NC, P o SE) y pulse **Generar planes con Remedia**. La página se actualiza sola mientras el agente planificador trabaja.
4. Revise el tablero, el cronograma y cada plan AC-xx. Descargue el plan (HTML imprimible o `.md`).
5. **Seguimiento:** en cada plan, use «Registrar avance para el agente verificador» para marcar la contención, adjuntar la evidencia de cada acción o registrar la medición del indicador. El verificador dictamina y el tablero se actualiza.
6. Si un ciclo se corta (por ejemplo, por la cuota del plan gratuito), pulse **Reanudar con Remedia**: continúa sin duplicar planes.
7. Revise la **traza de los agentes** para auditar cada decisión.

## Configuración de los agentes

### Usar Gemini gratis (por defecto)
1. Entre a https://aistudio.google.com/apikey con su cuenta de Google y pulse **Create API key**.
2. Péguela en `.env` → `GEMINI_API_KEY=...` (deje `LLM_PROVIDER=gemini`).
3. Reinicie: `docker compose up -d` (o `flask --app wsgi run` en local).

El plan gratuito tiene límites de solicitudes por minuto y por día (vea los suyos en https://aistudio.google.com/rate-limit). La app espera `LLM_MIN_INTERVAL` segundos entre llamadas y reintenta automáticamente ante un error 429; si se agota la cuota diaria, la evaluación termina con un mensaje claro y puede relanzarse al día siguiente.

| Variable | Por defecto | Descripción |
|----------|-------------|-------------|
| `LLM_PROVIDER` | `gemini` | `gemini` · `anthropic` · `openai_compat` |
| `GEMINI_MODEL` | `gemini-3.5-flash` | Modelo de Gemini |
| `LLM_REASONING_EFFORT` | `medium` | `minimal` · `low` · `medium` · `high` |
| `LLM_MIN_INTERVAL` | `6` | Segundos entre llamadas (súbalo si recibe muchos 429) |
| `LLM_BASE_URL` / `LLM_API_KEY` / `LLM_MODEL` | — | Solo para `openai_compat` (Groq, OpenRouter, Ollama) |
| `ANTHROPIC_MODEL` | `claude-opus-5-5` | Solo para `anthropic` |
| `AGENT_EFFORT` | `high` | Solo para `anthropic` (`low`…`max`) |
| `AGENT_USE_FALLBACKS` | `true` | Solo para `anthropic`: modelo de respaldo si el principal declina |
| `AGENT_MAX_TURNS` | `60` | Máximo de iteraciones del bucle por ejecución |
| `VALIDATION_RETRIES` | `2` | Veces que el orquestador devuelve al agente lo que falta antes del fallback |

## Privacidad de la propia herramienta
El contexto de la organización se envía a la API del proveedor (Google o Anthropic), alojada fuera del Perú. En el **plan gratuito de Gemini, Google puede usar los datos para mejorar sus productos**: úselo solo con casos ficticios o información no confidencial. Con Ollama local los datos no salen de su equipo. **No cargue datos personales de titulares** en las evidencias: describa las prácticas. Ver la sección "Controles aplicados a la propia aplicación" en [docs/cobertura-normativa.md](docs/cobertura-normativa.md).

> Diagnóstico técnico orientativo; no constituye asesoría legal vinculante.
