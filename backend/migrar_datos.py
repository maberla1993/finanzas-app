# Script de migración de datos desde SQLite a PostgreSQL
# ¿Qué hace este script?
# 1. Lee los registros de SQLite.
# 2. Comprueba que PostgreSQL está vacío.
# 3. Convierte cada registro en su correspondiente modelo SQLAlchemy.
# 4. Inserta los datos conservando sus identificadores.
# 5. Ajusta las secuencias de PostgreSQL para que los siguientes registros reciban identificadores nuevos.
# Importante: este script está preparado para ejecutarse una sola vez sobre la base de datos PostgreSQL vacía que hemos comprobado. No borra ni modifica SQLite.

import sqlite3
from pathlib import Path

from sqlalchemy import text

from database import SessionLocal, engine
from models import GastoDB, IngresoDB, PresupuestoDB


# Localizar la base de datos SQLite original con Path(__file__)
SQLITE_DB = Path(__file__).resolve().parent / "finanzas.db"


def migrar_datos():

    # Comprobar que existe la base de datos original
    if not SQLITE_DB.exists():
        raise FileNotFoundError("No se encuentra finanzas.db")

    # Conectar con SQLite
    conexion = sqlite3.connect(SQLITE_DB)
    conexion.row_factory = sqlite3.Row

    try:
        # Leer los datos de las tres tablas
        gastos = conexion.execute(
            "SELECT * FROM gastos"
        ).fetchall()

        ingresos = conexion.execute(
            "SELECT * FROM ingresos"
        ).fetchall()

        presupuestos = conexion.execute(
            "SELECT * FROM presupuestos"
        ).fetchall()

    finally:
        conexion.close()

    with SessionLocal() as db:

        # Evitar insertar datos duplicados si ya hay registros
        tablas = [GastoDB, IngresoDB, PresupuestoDB]

        for tabla in tablas:
            if db.query(tabla).count() > 0:
                raise RuntimeError(
                    "PostgreSQL no está vacío. Se cancela la migración."
                )

        # Convertir los registros de SQLite a modelos SQLAlchemy
        objetos = []

        for gasto in gastos:
            objetos.append(GastoDB(**dict(gasto)))

        for ingreso in ingresos:
            objetos.append(IngresoDB(**dict(ingreso)))

        for presupuesto in presupuestos:
            objetos.append(PresupuestoDB(**dict(presupuesto)))

        # Insertar todos los registros
        db.add_all(objetos)
        db.commit()

    # Actualizar las secuencias de identificadores de PostgreSQL
    with engine.begin() as conexion_pg:
        for tabla in ["gastos", "ingresos", "presupuestos"]:
            conexion_pg.execute(
                text(f"""
                    SELECT setval(
                        pg_get_serial_sequence('{tabla}', 'id'),
                        COALESCE((SELECT MAX(id) FROM {tabla}), 1),
                        EXISTS(SELECT 1 FROM {tabla})
                    )
                """)
            )

    print("Migración completada correctamente.")
    print(f"Gastos: {len(gastos)}")
    print(f"Ingresos: {len(ingresos)}")
    print(f"Presupuestos: {len(presupuestos)}")


if __name__ == "__main__":
    migrar_datos()
