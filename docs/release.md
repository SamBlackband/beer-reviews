# Release Checklist — Beer Reviews

## Before Every Release

1. All tests pass: `python -m pytest tests/ -v`
2. Critical lint clean: `flake8 . --count --select=E9,F63,F7,F82 --exclude=venv,.git,__pycache__,data`
3. `.env.example` reflects all current env vars
4. `README.md` commands are up to date

## Versioning

No formal versioning scheme yet — tag releases manually: `git tag v0.x.0`
