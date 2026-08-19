# Movie Analyzer

Ingests movie rows (`id, rating, movie_title, certified_fresh`) and returns the top-rated
certified-fresh titles.

## Setup

Choose **one** shell and follow only those commands:

**PowerShell:**
```powershell
python -m venv .venv              # Create virtual environment
.\.venv\Scripts\Activate.ps1      # Activate it (PowerShell-specific path)
pip install -r requirements.txt   # Install dependencies
```

**Git Bash:**
```bash
python -m venv .venv              # Create virtual environment
source .venv/Scripts/activate     # Activate it (Bash-specific syntax)
pip install -r requirements.txt   # Install dependencies (same for both)
```

> **Choose your shell and stick with it.** Mixing PowerShell and Bash commands will break the venv activation.

## Run

```python
from pathlib import Path
from movie_analyzer import load_movies, top_certified_fresh

movies = load_movies(Path("data/movies.csv"))
for rank, movie in enumerate(top_certified_fresh(movies), start=1):
    print(f"{rank:2}. {movie.rating:4.1f}  {movie.title}")
```

## Test

```bash
python -m pytest -q
```

## Design notes

- `Movie` is a frozen, slotted dataclass — immutable and light on memory.
- Parsing and ranking are separate functions, so each is easy to test on its own.
- CSV booleans come in as strings, so they're normalized explicitly (`bool("false")` is `True`).
- For a large table the top-N should be a SQL query (`ORDER BY rating DESC LIMIT 10`) with an
  index on `(certified_fresh, rating)`; the in-memory version is fine for this sample.