from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator

from app import config

# Environment variables
psql_host_server = config.PSQL_HOST_SERVER
psql_user = config.PSQL_USER
psql_password = config.PSQL_PASSWORD
psql_db = config.PSQL_DATABASE

DATABASE_URL = f"postgresql://{psql_user}:{psql_password}@{psql_host_server}/{psql_db}"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    future=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()

def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

