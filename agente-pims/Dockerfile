FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app ./app
COPY skills ./skills
COPY scripts ./scripts
COPY wsgi.py .

# Usuario sin privilegios (mínimo privilegio)
RUN useradd --create-home --uid 10001 pims && chown -R pims /srv
USER pims

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/salud').status==200 else 1)"

# --preload: inicializa la BD una sola vez. Los hilos permiten ejecutar el flujo agéntico en segundo plano.
CMD ["gunicorn", "wsgi:app", "--preload", "--bind", "0.0.0.0:8000", "--workers", "2", "--threads", "4", "--timeout", "120", "--access-logfile", "-"]
