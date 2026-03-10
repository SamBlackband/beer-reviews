import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from webapp.app import app as flask_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/test.db")
    from src.database import session as s
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from src.models.beer import Base
    engine = create_engine(f"sqlite:///{tmp_path}/test.db", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    s.engine = engine
    s.SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    flask_app._db_initialized = True
    flask_app.config["TESTING"] = True
    flask_app.config["SECRET_KEY"] = "test-secret"
    with flask_app.test_client() as c:
        yield c


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200


def test_index_empty(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"No beers reviewed yet" in r.data


def test_add_beer(client):
    r = client.post("/beers/add", data={
        "name": "Punk IPA",
        "brewery": "BrewDog",
        "style": "IPA",
        "rating": "4.5",
        "notes": "Citrusy and hoppy.",
    }, follow_redirects=True)
    assert r.status_code == 200
    assert b"Punk IPA" in r.data


def test_add_beer_missing_name(client):
    r = client.post("/beers/add", data={
        "name": "",
        "brewery": "BrewDog",
        "rating": "3",
    }, follow_redirects=True)
    assert b"required" in r.data


def test_add_beer_bad_rating(client):
    r = client.post("/beers/add", data={
        "name": "Test",
        "brewery": "ACME",
        "rating": "99",
    }, follow_redirects=True)
    assert b"Rating must be" in r.data


def test_edit_and_delete_beer(client):
    client.post("/beers/add", data={
        "name": "Lager",
        "brewery": "Carlsberg",
        "rating": "3.0",
    }, follow_redirects=True)
    # Edit
    r = client.post("/beers/1/edit", data={
        "name": "Lager Updated",
        "brewery": "Carlsberg",
        "rating": "3.5",
    }, follow_redirects=True)
    assert b"Lager Updated" in r.data
    # Delete
    r = client.post("/beers/1/delete", follow_redirects=True)
    assert r.status_code == 200
