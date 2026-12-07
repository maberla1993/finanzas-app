# DATABASE_URL: contiene la URL de conexión a la base de datos PostgreSQL. Se encuentra en el archivo .env y se carga automáticamente al iniciar la aplicación.
# SessionLocal: permite crear sesiones para consultar, insertar, modificar y eliminar registros.
# Base: será la clase de la que heredarán nuestros modelos de base de datos.

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

# Cargar variables de entorno desde .env
load_dotenv()

# Obtener la URL de conexión
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("No se ha configurado DATABASE_URL en el archivo .env")

# Crear conexión con PostgreSQL
engine = create_engine(DATABASE_URL)

# Crear sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
