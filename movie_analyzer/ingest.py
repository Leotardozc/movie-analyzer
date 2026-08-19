import csv 
from pathlib import Path

from .models import Movie

_TRUE = {"true", "1", "yes", "t"}

def load_movies(path: Path) -> list[Movie]:
    with path.open(newline="", encoding="utf-8") as f:
        return [
            Movie(
                id=int(row["id"]),
                rating=float(row["rating"]),
                title=row["movie_title"],
                certified_fresh=row["certified_fresh"].strip().lower() in _TRUE,
            )
            for row in csv.DictReader(f)
        ]