import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Use PostgreSQL on Vercel and SQLite for local development.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./skillio.db")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+psycopg://", 1)
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://", 1)

engine_options = {"pool_pre_ping": True}
if DATABASE_URL.startswith("sqlite"):
    engine_options["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **engine_options)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base declarative so models can import it
Base = declarative_base()

# Import models after `Base` is defined so they register correctly
from app.models import user, resume, analysis, interview, chat_history, job_description  # noqa: E402

# Create tables
Base.metadata.create_all(bind=engine)
print(">>> DATABASE.PY LOADED <<<")
