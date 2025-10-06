from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 👇 Cadena de conexión a MySQL (Laragon usa root sin contraseña por defecto)
DATABASE_URL = "mysql+mysqlconnector://root:@localhost:3306/bookstore"

# Crear el motor de conexión
engine = create_engine(DATABASE_URL, echo=True)

# Sesiones de base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para los modelos
Base = declarative_base()

# Dependencia para obtener la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Función para crear tablas
def create_tables():
    import models  # 👈 importa modelos para que SQLAlchemy los registre
    Base.metadata.create_all(bind=engine)