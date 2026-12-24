import pytest

from movie_analyzer import Movie, parse_movies

def test_parse_builds_typed_movies():
    rows = [[1, 9.0, "Interstellar", True], [2, 8.5, "Fast and the Furious", True]]
    assert parse_movies(rows)[0] == Movie(1, 9.0, "Interstellar", True)

def test_from_row_coerces_types():
    movie = Movie.from_row(["3", "7.2", "Morbius", 0])
    assert movie == Movie(3, 7.2, "Morbius", False)
    assert isinstance(movie.id, int) and isinstance(movie.rating, float)

@pytest.mark.parametrize(
    "value, expected",
    [
        ("false", False),
        ("0", False),
        ("", False),
        ("true", True),
        (" TRUE ", True),
        ("yes", True),
        (True, True),
        (False, False),
    ],
)
def test_from_row_reads_certified_fresh(value, expected):
    # text values must be compared, because bool("false") is True
    assert Movie.from_row([3, 7.2, "Morbius", value]).certified_fresh is expected
