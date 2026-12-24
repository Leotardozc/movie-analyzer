from __future__ import annotations
from dataclasses import dataclass

_TRUE = {"true", "1", "yes", "t"}


def parse_bool(value: object) -> bool:
    # bool("false") is True, so text has to be compared instead
    if isinstance(value, str):
        return value.strip().lower() in _TRUE
    return bool(value)


@dataclass(frozen=True, slots=True)
class Movie:
    id: int
    rating: float
    title: str
    certified_fresh: bool

    @classmethod
    def from_row(cls, row: list) -> Movie:
        # coerce csv strings to proper types
        movie_id, rating, title, certified_fresh = row
        return cls(int(movie_id), float(rating), str(title), parse_bool(certified_fresh))

def parse_movies(rows: list[list]) -> list[Movie]:
    return [Movie.from_row(row) for row in rows]