from movie_analyzer import Movie, load_movies

HEADER = "id,rating,movie_title,certified_fresh\n"


def write_csv(tmp_path, text):
    path = tmp_path / "movies.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_load_movies_builds_typed_movies(tmp_path):
    # csv values are text, so each one should be converted to its proper type
    path = write_csv(
        tmp_path, HEADER + "1,9.0,Interstellar,true\n3,7.2,Morbius,false\n"
    )
    assert load_movies(path) == [
        Movie(1, 9.0, "Interstellar", True),
        Movie(3, 7.2, "Morbius", False),
    ]


def test_load_movies_keeps_commas_and_accents_in_titles(tmp_path):
    path = write_csv(
        tmp_path,
        HEADER + '1,8.8,"The Good, the Bad and the Ugly",true\n2,8.3,Amélie,true\n',
    )
    assert [m.title for m in load_movies(path)] == [
        "The Good, the Bad and the Ugly",
        "Amélie",
    ]


def test_load_movies_with_only_a_header(tmp_path):
    assert load_movies(write_csv(tmp_path, HEADER)) == []
