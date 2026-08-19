from operator import attrgetter
from .models import Movie

def top_certified_fresh(movies: list[Movie], limit: int = 10) -> list[Movie]:
    fresh = (m for m in movies if m.certified_fresh)
    return sorted(fresh, key=attrgetter("rating"), reverse=True)[:limit]

