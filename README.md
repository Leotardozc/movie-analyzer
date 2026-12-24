# Movie Analyzer

A small Python package that loads movies from a CSV file and returns the
top-rated ones that are certified fresh. It uses only the standard library at
runtime and has unit tests for parsing and ranking.

## Example

```python
from pathlib import Path
from movie_analyzer import load_movies, top_certified_fresh

movies = load_movies(Path("data/movies.csv"))
for rank, movie in enumerate(top_certified_fresh(movies, limit=5), start=1):
    print(f"{rank}. {movie.rating:.1f}  {movie.title}")
```

Output with the sample data:

```text
1. 9.3  The Dark Knight
2. 9.2  Inception
3. 9.1  Schindler's List
4. 9.0  Interstellar
5. 8.9  Spirited Away
```

## Setup

You need Python 3.10 or newer.

```bash
git clone https://github.com/Leotardozc/movie-analyzer.git
cd movie-analyzer
python -m venv .venv
```

Activate the virtual environment with the command for your shell:

| Shell | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Windows Git Bash | `source .venv/Scripts/activate` |
| macOS or Linux | `source .venv/bin/activate` |

Then install the dependencies:

```bash
pip install -r requirements.txt
```

Run the example from the project folder, so that Python can find the package
and the sample data.

## Data format

The CSV file needs a header row with these columns:

| Column | Type | Example |
| --- | --- | --- |
| `id` | integer | `4` |
| `rating` | number | `9.3` |
| `movie_title` | text | `The Dark Knight` |
| `certified_fresh` | `true`, `1`, `yes` or `t` in any case; anything else is false | `true` |

If a row has a missing or invalid `id` or `rating`, `load_movies` raises a
`ValueError` that names the file and line. If the header is missing a column, the
error names the column.

## Functions

| Function | What it does |
| --- | --- |
| `load_movies(path)` | Reads a CSV file into a list of `Movie` objects |
| `parse_movies(rows)` | Builds `Movie` objects from rows already in Python, using the same true and false values as the CSV file |
| `top_certified_fresh(movies, limit=10)` | Returns the certified-fresh movies, highest rating first |

## Project structure

```text
movie_analyzer/
  models.py      Movie dataclass and row parsing
  ingest.py      CSV loader
  analyzer.py    Filtering and ranking
tests/           Unit tests
data/movies.csv  Sample data
```

## Tests

```bash
python -m pytest -q
```

## Design notes

- `Movie` is a frozen dataclass with slots, so objects can't be changed by
  accident and use less memory.
- Loading, parsing and ranking are separate, so each part can be tested on its
  own.
- `bool("false")` is `True` in Python, so text values are compared with a list
  of accepted values instead.
- Ranking happens in memory, which is fine for small files. For a large table,
  a SQL query with `ORDER BY rating DESC LIMIT 10` and an index on
  `(certified_fresh, rating)` would be a better fit.
