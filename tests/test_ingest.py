import pytest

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


@pytest.mark.parametrize("bad_row", ["2,,Cats,false", "2,good,Cats,false", "x,6.4,Cats,false"])
def test_load_movies_reports_the_line_of_a_bad_row(tmp_path, bad_row):
    # line 1 is the header, so the second movie is on line 3
    path = write_csv(tmp_path, HEADER + "1,9.0,Interstellar,true\n" + bad_row + "\n")
    with pytest.raises(ValueError, match=r"movies\.csv, line 3: bad id or rating"):
        load_movies(path)


def test_load_movies_names_missing_columns(tmp_path):
    path = write_csv(tmp_path, "id,movie_title\n1,Interstellar\n")
    with pytest.raises(
        ValueError, match=r"movies\.csv: missing columns: rating, certified_fresh"
    ):
        load_movies(path)
