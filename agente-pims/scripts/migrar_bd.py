"""Copia el contenido de una base Remedia a otra: p. ej. la SQLite de desarrollo (pims-dev.db, con los ciclos UNSA
poblados y el ciclo #1 planificado con Gemini) a la PostgreSQL del servidor. No usa el LLM.

Copia todas las tablas en orden de dependencias, conservando los id (así los enlaces entre ciclos, planes y chats
siguen valiendo) y ajusta las secuencias de PostgreSQL para que los registros nuevos no choquen.
Por seguridad no escribe en un destino que ya tenga ciclos, salvo con --reemplazar (que vacía el destino primero).

En el servidor (desde agente-pims/, con los contenedores arriba):
    docker compose cp pims-dev.db web:/tmp/pims-dev.db
    docker compose exec web python scripts/migrar_bd.py --origen sqlite:////tmp/pims-dev.db [--reemplazar]
El destino por defecto es DATABASE_URL (en el contenedor, la PostgreSQL de docker compose).
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import create_engine, func, inspect, select, text  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--origen", required=True, help="URL de la base origen, p. ej. sqlite:////tmp/pims-dev.db")
    ap.add_argument("--destino", default=os.getenv("DATABASE_URL", ""), help="URL destino (por defecto DATABASE_URL)")
    ap.add_argument("--reemplazar", action="store_true", help="Vacía el destino antes de copiar")
    args = ap.parse_args()
    if not args.destino:
        raise SystemExit("Indique --destino o defina DATABASE_URL.")
    destino_url = args.destino.replace("postgres://", "postgresql://", 1)

    # create_app crea las tablas del destino y aplica las migraciones ligeras del proyecto
    os.environ["DATABASE_URL"] = destino_url
    from app import create_app
    from app.extensions import db
    app = create_app(marcar_huerfanas=False)

    origen = create_engine(args.origen)
    faltan = {t.name for t in db.metadata.sorted_tables} - set(inspect(origen).get_table_names())
    if faltan:
        raise SystemExit(f"La base origen no tiene las tablas {sorted(faltan)}: ¿es una base de Remedia?")

    with app.app_context():
        destino = db.engine
        tablas = db.metadata.sorted_tables  # padres antes que hijos
        with destino.connect() as c:
            ciclos = c.execute(select(func.count()).select_from(db.metadata.tables["evaluacion"])).scalar()
        if ciclos and not args.reemplazar:
            raise SystemExit(f"El destino ya tiene {ciclos} ciclos. Use --reemplazar para vaciarlo y copiar.")

        with origen.connect() as o, destino.begin() as d:
            for t in reversed(tablas):
                d.execute(t.delete())
            for t in tablas:
                filas = [dict(f._mapping) for f in o.execute(select(t))]
                if filas:
                    d.execute(t.insert(), filas)
                print(f"  {t.name:<20} {len(filas):>5} filas")
            if destino.dialect.name == "postgresql":
                for t in tablas:
                    pk = list(t.primary_key.columns)
                    if len(pk) == 1 and pk[0].type.python_type is int and pk[0].autoincrement in (True, "auto"):
                        d.execute(text(f"SELECT setval(pg_get_serial_sequence('{t.name}', '{pk[0].name}'), "
                                       f"COALESCE((SELECT MAX({pk[0].name}) FROM {t.name}), 0) + 1, false)"))
        print(f"Copia lista: {args.origen} → {destino.url.render_as_string(hide_password=True)}")


if __name__ == "__main__":
    main()
