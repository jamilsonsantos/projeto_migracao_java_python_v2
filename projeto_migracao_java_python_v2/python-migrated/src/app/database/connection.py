import os
from sqlalchemy import create_engine


def build_database_url() -> str:
    driver = os.getenv("DB_DRIVER", "postgresql+psycopg2")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "appdb")
    user = os.getenv("DB_USER", "appuser")
    password = os.getenv("DB_PASSWORD", "apppass")
    return f"{driver}://{user}:{password}@{host}:{port}/{name}"


def get_engine():
    return create_engine(build_database_url(), future=True)
