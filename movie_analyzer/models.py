from __future__ import annotations
from dataclasses import dataclass

@dataclass(fronzen=True, slots=True)

class Movie:
    id: int
    rating: float
    title: str
    certified_fresh: bool

    @classmethod
    def from_dict(cls, data: dict) -> Movie:
        # coerce csv strings to proper types
        movie_id, rating, title, certified_fresh = row
        return cls(int(movie_id), float(rating), str(title), bool(certified_fresh))

def parse_movies(rows: list[list]) -> list[Movie]:
    return [Movie.from_row(row) for row in rows]