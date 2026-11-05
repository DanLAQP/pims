import logging

from flask import Flask

from .config import Config
from .extensions import db


def create_app(config_class=Config) -> Flask:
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
        cli.marcar_ejecuciones_huerfanas()
        # gunicorn --preload: el maestro inicializa una sola vez; cada worker abre sus propias conexiones.
        db.engine.dispose()

    @app.after_request
    def cabeceras_seguridad(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "DENY")
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        return resp

    return app
