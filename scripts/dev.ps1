# Start the Beer Reviews dev server
Set-Location $PSScriptRoot\..
if (-not (Test-Path "venv")) {
    python -m venv venv
    .\venv\Scripts\pip install -r requirements.txt
}
.\venv\Scripts\Activate.ps1
if (-not (Test-Path "data\beer_reviews.db")) {
    python scripts\init_db.py
}
python webapp\app.py
