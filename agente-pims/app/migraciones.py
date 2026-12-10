"""Migración ligera al arranque: agrega columnas nuevas de los modelos a tablas existentes, sin borrar datos.
Suficiente para este proyecto (solo se agregan columnas); para cambios mayores usar Alembic."""
import logging

from sqlalchemy import inspect, text

from .extensions import db

log = logging.getLogger(__name__)

# Valores por defecto SQL para filas existentes (los defaults de SQLAlchemy son del lado de Python)
DEFAULTS = {"origen": "'evaluador'", "informe_origen": "''", "controles_txt": "''", "tratamiento_txt": "''",
            "version": "1", "medicion": "''", "dictamen": "''", "historial": "'[]'", "evidencia_presentada": "''",
            "procedimiento": "''", "prefijo_capa": "''", "nc_similares": "''", "reincidencia_de": "''",
            "cambios_sgpi": "''", "escalamiento": "''"}


def migrar():
    insp = inspect(db.engine)
    tablas = set(insp.get_table_names())
    with db.engine.begin() as con:
        for tabla in db.metadata.sorted_tables:
            if tabla.name not in tablas:
                continue
            existentes = {c["name"]: c for c in insp.get_columns(tabla.name)}
            for col in tabla.columns:
                if col.name not in existentes:
                    tipo = col.type.compile(dialect=db.engine.dialect)
                    defecto = f" DEFAULT {DEFAULTS[col.name]}" if col.name in DEFAULTS else ""
                    con.execute(text(f'ALTER TABLE {tabla.name} ADD COLUMN {col.name} {tipo}{defecto}'))
                    log.info("Migración: %s.%s agregado", tabla.name, col.name)
                elif (db.engine.dialect.name == "postgresql" and getattr(col.type, "length", None)
                      and getattr(existentes[col.name]["type"], "length", None)
                      and existentes[col.name]["type"].length < col.type.length):
                    con.execute(text(f"ALTER TABLE {tabla.name} ALTER COLUMN {col.name} TYPE VARCHAR({col.type.length})"))
                    log.info("Migración: %s.%s ampliado a %s", tabla.name, col.name, col.type.length)
                elif col.nullable and not existentes[col.name]["nullable"] and db.engine.dialect.name == "postgresql":
                    con.execute(text(f"ALTER TABLE {tabla.name} ALTER COLUMN {col.name} DROP NOT NULL"))
                    log.info("Migración: %s.%s ahora admite nulos", tabla.name, col.name)
        if "evaluacion" in tablas:
            con.execute(text("UPDATE evaluacion SET fecha_inicio = CAST(creado AS DATE) WHERE fecha_inicio IS NULL"))
