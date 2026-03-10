# Copilot Instructions — Beer Reviews

**Tech Stack:** Python 3.12, Flask 3, SQLAlchemy 2.0, SQLite, Jinja2, Bootstrap 5

## Build & Test

```bash
pip install -r requirements.txt
python scripts/init_db.py           # Creates data/beer_reviews.db

# Single test file
python -m pytest tests/unit/test_models.py -v

# Full suite
python -m pytest tests/ -v --tb=short

# With coverage
python -m pytest tests/ --cov=src --cov=webapp --cov-report=term-missing

# Critical lint (must be 0 errors)
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=venv,.git,__pycache__,data

# Run app
python webapp/app.py   # http://localhost:5001
```

## Architecture

```
src/models/beer.py        Beer SQLAlchemy model (id, name, brewery, style, rating, notes, date_added)
src/database/session.py   engine, SessionLocal, init_db(), get_db()
webapp/app.py             Flask app — all routes, flash messages, form validation
webapp/templates/         base.html, index.html, add.html, detail.html, edit.html
tests/unit/               Model-level tests
tests/integration/        Route/response tests via Flask test client
```

## Key Conventions

- `SessionLocal()` is used directly in routes (not `get_db()` generator) — open/close explicitly in try/finally
- Rating stored as `Float` (supports half-stars: 1.0, 1.5 … 5.0); validated server-side in routes
- DB auto-initialized via `before_request` hook on first request (or via `scripts/init_db.py`)
- Templates use Bootstrap 5 CDN — no build step needed
- `data/` directory is git-ignored; `sqlite:///data/beer_reviews.db` is the default DB path
