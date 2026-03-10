"""Initialize the database — creates data/beer_reviews.db with all tables."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database.session import init_db

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    init_db()
    print("Database initialized: data/beer_reviews.db")
