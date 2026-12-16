# STATUS

## What was built

`isbn-organizer` — a small, local-first Python CLI for tracking book
identifiers (ISBN, title, format, imprint, purchase link) for authors and
small presses. Data lives in a local JSON file (default:
`isbn_organizer.json` in the current folder). ISBN-10 and ISBN-13 check
digits are validated on entry, duplicate ISBNs are rejected, and entries can
be listed, shown, removed, and exported to JSON or CSV. No accounts, no API
keys, no network, no secrets.

Built for Dylan Asdale / Asdale Dynamics, LLC, inspired by the real problem
of losing ISBNs across editions of *The Massive AI Manual*.

## Files

- `idea.md` — problem statement and build verdict (VERDICT: BUILD)
- `isbn_organizer/__init__.py` — package version
- `isbn_organizer/__main__.py` — `python3 -m isbn_organizer` entry point
- `isbn_organizer/isbn.py` — ISBN-10/ISBN-13 validation (check digits)
- `isbn_organizer/storage.py` — local JSON load/save/add/remove
- `isbn_organizer/cli.py` — argparse CLI: add, list, show, remove, export
- `tests/test_isbn.py` — 20 pytest cases: ISBN validation, entry validation,
  duplicates, storage round-trip
- `README.md` — warm, beginner-friendly usage with copy-paste commands,
  credit to Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `.gitignore` — excludes `__pycache__`, `*.pyc`, data file
- `STATUS.md` — this file

## How to run

```sh
python3 -m isbn_organizer --version
python3 -m isbn_organizer add --isbn 978-1-4028-9462-6 --title "The Massive AI Manual" --format paperback --imprint "Asdale Dynamics" --link "https://dylanasdale.github.io"
python3 -m isbn_organizer list
python3 -m isbn_organizer show --isbn 9781402894626
python3 -m isbn_organizer export --format json --output books.json
python3 -m isbn_organizer remove --isbn 9781402894626
# custom data file:
python3 -m isbn_organizer --data my_library.json <command>
```

Run tests:

```sh
python3 -m pytest
```

## Verification results

- `python3 -m pytest`: 20 passed
- End-to-end CLI exercised: add (2 entries), list, show, export CSV, export
  JSON, remove, and invalid-ISBN rejection (`exit=1`, error to stderr)
- Imports verified: `isbn_organizer.cli`, `isbn_organizer.isbn`,
  `isbn_organizer.storage`
- No test data files committed; temp verification files kept in /tmp only

## Known gaps

- No installed console script; invoked via `python3 -m isbn_organizer`
- Duplicate detection is by exact normalized ISBN only
- One data file at a time, selected with `--data`
- Export overwrites the output file without confirmation
