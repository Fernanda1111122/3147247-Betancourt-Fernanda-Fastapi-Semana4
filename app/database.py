# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde archivo .env
load_dotenv()

# Obtener la URL de la base de datos desde variable de entorno o usar SQLite por defecto
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")

# Crear engine SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Solo para SQLite
)

# Crear sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos (declarativa)
Base = declarative_base()

# Dependencia para obtener sesión DB en FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

import logging

logging.basicConfig()
logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)

# Engine con echo para ver SQL queries
engine = create_engine(DATABASE_URL, echo=True)