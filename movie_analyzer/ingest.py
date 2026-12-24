import csv
from pathlib import Path

from .models import Movie, parse_bool

_COLUMNS = ("id", "rating", "movie_title", "certified_fresh")


def load_movies(path: Path) -> list[Movie]:
    movies = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in _COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(missing)}")
        for row in reader:
            try:
                movie_id = int(row["id"])
                rating = float(row["rating"])
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"{path.name}, line {reader.line_num}: bad id or rating "
                    f"(id={row['id']!r}, rating={row['rating']!r})"
                ) from error
            movies.append(
                Movie(
                    id=movie_id,
                    rating=rating,
                    title=row["movie_title"],
                    certified_fresh=parse_bool(row["certified_fresh"]),
                )
            )
    return movies
