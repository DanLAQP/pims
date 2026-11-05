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
├── Dockerfile · docker-compose.yml · Caddyfile · .env.example
```

## Ejecución local (sin Docker, con SQLite)
```bash
python -m venv .venv
.venv\Scripts\activate            # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env            # complete GEMINI_API_KEY, SECRET_KEY, ADMIN_PASSWORD
flask --app wsgi run --debug      # http://127.0.0.1:5000
```
Pruebas sin consumir la API: `python tests/test_remedia_offline.py` (flujo principal), `test_gemini_offline.py` y `test_flujo_offline.py` (ruta con evaluador)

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
4. Levante el servicio con HTTPS automático (Caddy obtiene el certificado de Let's Encrypt):
   ```bash
   docker compose --profile https up -d --build
   ```
5. Abra solo los puertos 80/443 en el firewall (`ufw allow 80,443/tcp`). La app (8000) queda en 127.0.0.1 y PostgreSQL no se publica.
6. Respaldo de la base de datos:
   ```bash
   docker compose exec db pg_dump -U pims pims > respaldo-$(date +%F).sql
   ```
7. Actualizar a una nueva versión: `git pull && docker compose --profile https up -d --build`

> Si ya usa Nginx en el VPS, omita el perfil `https` y haga `proxy_pass http://127.0.0.1:8000`.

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
