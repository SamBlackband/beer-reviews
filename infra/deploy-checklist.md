# Deploy Checklist — Beer Reviews

## Pre-Deploy

- [ ] `SECRET_KEY` set to a strong random value (not the default)
- [ ] `DATABASE_URL` set (SQLite default is fine for single-server; use PostgreSQL for multi-instance)
- [ ] `FLASK_ENV=production` in environment
- [ ] `data/` directory exists and is writable
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] DB initialized: `python scripts/init_db.py`
- [ ] All tests pass: `python -m pytest tests/ -v`
- [ ] Critical lint passes: `flake8 . --count --select=E9,F63,F7,F82 --exclude=venv,.git,__pycache__,data`

## VPS / Production (Placeholder)

- [ ] Reverse proxy configured (nginx / Caddy)
- [ ] App served via gunicorn: `gunicorn -w 4 "webapp.app:app"`
- [ ] Process manager configured (systemd / supervisor)
- [ ] HTTPS enabled

## Health Check

`GET /health` → `{"status": "ok"}` (200)
