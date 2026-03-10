# Beer Reviews

CRUD web app for logging beers you've tried — add a beer, rate it (1–5), and save tasting notes.

**Tech Stack:** Python 3.12, Flask, SQLAlchemy, SQLite, Bootstrap 5, Jinja2

## Quickstart

```bash
cd projects/beer-reviews
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
cp .env.example .env
python scripts/init_db.py
python webapp/app.py           # http://localhost:5001
```

## Commands

```bash
# Run app
python webapp/app.py

# Run tests
python -m pytest tests/ -v --tb=short

# Single test file
python -m pytest tests/unit/test_models.py -v

# With coverage
python -m pytest tests/ --cov=src --cov=webapp --cov-report=term-missing

# Critical lint
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=venv,.git,__pycache__,data
```

## Routes

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | List all reviews |
| GET/POST | `/beers/add` | Add a beer |
| GET | `/beers/<id>` | View detail |
| GET/POST | `/beers/<id>/edit` | Edit a beer |
| POST | `/beers/<id>/delete` | Delete a beer |
| GET | `/health` | Health check |

## Structure

```
src/models/       SQLAlchemy models
src/database/     DB session and init
webapp/           Flask app, templates, static
tests/unit/       Unit tests
tests/integration/ Integration tests
scripts/          init_db.py, dev.ps1
infra/            Deployment checklist
data/             SQLite DB (git-ignored)
```
