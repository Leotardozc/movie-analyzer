import csv 
from pathlib import Path

from .models import Movie, parse_bool

def load_movies(path: Path) -> list[Movie]:
    with path.open(newline="", encoding="utf-8") as f:
        return [
            Movie(
                id=int(row["id"]),
                rating=float(row["rating"]),
                title=row["movie_title"],
                certified_fresh=parse_bool(row["certified_fresh"]),
            )
            for row in csv.DictReader(f)
        ]