from movie_analyzer import Movie, parse_movies

def test_parse_builds_typed_movies():
    rows = [[1, 9.0, "Interstellar", True], [2, 8.5, "Fast and the Furious", True]]
    assert parse_movies(rows)[0] == Movie(1, 9.0, "Interstellar", True)

def test_from_row_coerces_types():
    movie = Movie.from_row(["3", "7.2", "Morbius", 0])
    assert movie == Movie(3, 7.2, "Morbius", False)
    assert isinstance(movie.id, int) and isinstance(movie.rating, float)
