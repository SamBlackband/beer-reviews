import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.models import Base

DB_PATH = os.getenv("DATABASE_URL", "sqlite:///data/beer_reviews.db")

engine = create_engine(DB_PATH, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
