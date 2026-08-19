from movie_analyzer import parse_movies, top_certified_fresh

ROWS = [
    [1, 9.0, "Interstellar", True],
    [2, 8.5, "Fast and the Furious", True],
    [3, 7.2, "Morbius", False],
    [4, 9.3, "The Dark Knight", True],
    [5, 6.1, "Transformers", False],
]

def test_excludes_not_certified_fresh():
    # only return movies where certified_fresh is True
    titles = {m.title for m in top_certified_fresh(parse_movies(ROWS))}
    assert titles.isdisjoint({"Morbius", "Transformers"})


def test_ordered_by_rating_desc():
    # results should be sorted highest rating first
    result = top_certified_fresh(parse_movies(ROWS))
    assert [m.rating for m in result] == sorted((m.rating for m in result), reverse=True)


def test_respects_limit():
    # limit parameter controls how many we return
    result = top_certified_fresh(parse_movies(ROWS), limit=2)
    assert len(result) == 2
    assert result[0].title == "The Dark Knight"


def test_empty_input():
    # if input is empty, return empty list
    assert top_certified_fresh([]) == []