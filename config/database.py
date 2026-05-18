import os
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()


def init_app(app):
    """Inicializa SQLAlchemy con la aplicación Flask."""
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL no está definida en el archivo .env")

    # SQLAlchemy requiere 'postgresql://' en lugar de 'postgres://'
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    # Importante: Supabase usa el schema 'vehiculos', lo configuramos aquí
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "connect_args": {"options": "-csearch_path=vehiculos"},
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }

    db.init_app(app)