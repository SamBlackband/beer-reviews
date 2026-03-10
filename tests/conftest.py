import pytest

from src.database.session import SessionLocal, init_db
from src.models.beer import Beer


@pytest.fixture(autouse=True)
def setup_db(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/test.db")
    from src.database import session as s
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from src.models.beer import Base
    engine = create_engine(f"sqlite:///{tmp_path}/test.db", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    s.engine = engine
    s.SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    yield
    Base.metadata.drop_all(bind=engine)
