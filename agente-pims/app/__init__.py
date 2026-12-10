import logging
import os
import sys

from flask import Flask

from .config import Config
from .extensions import db


def _arranque_de_servidor() -> bool:
    """True al arrancar el servicio web (gunicorn o «flask run»); False en comandos CLI y scripts, que no deben
    marcar como interrumpidos los flujos que el servidor tiene en curso."""
    if os.environ.get("FLASK_RUN_FROM_CLI") == "true":
        return "run" in sys.argv[1:]
    return True


def create_app(config_class=Config, marcar_huerfanas: bool | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    db.init_app(app)

    from . import cli, routes
    app.register_blueprint(routes.bp)
    cli.registrar(app)

    with app.app_context():
        from .migraciones import migrar
        db.create_all()
        migrar()
        cli.sembrar_controles_si_falta()
        if _arranque_de_servidor() if marcar_huerfanas is None else marcar_huerfanas:
            cli.marcar_ejecuciones_huerfanas()
        # gunicorn --preload: el maestro inicializa una sola vez; cada worker abre sus propias conexiones.
        db.engine.dispose()

    @app.after_request
    def cabeceras_seguridad(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")  # /arquitectura enmarca los diagramas propios
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        return resp

    return app
