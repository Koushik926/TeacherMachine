import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

# Allow overriding DB URL via environment variable for flexibility.
SQLALCHEMY_DATABASE_URL = os.getenv("TEACHER_DB_URL", "sqlite:///./teacher_machine.db")

# SQLite needs check_same_thread=False
connect_args = {"check_same_thread": False} if SQLALCHEMY_DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Create database tables."""
    Base.metadata.create_all(bind=engine)
