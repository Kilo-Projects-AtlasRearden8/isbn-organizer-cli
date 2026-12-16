# STATUS

## What was built

`isbn-organizer` — a small, local-first Python CLI for tracking book
identifiers (ISBN, title, format, imprint, purchase link) for authors and
small presses. Data is stored in a local JSON file (default:
`isbn_organizer.json` in the current folder). ISBN-10 and ISBN-13 check
digits are validated on entry. Entries can be listed, shown, removed, and
exported to JSON or CSV. No accounts, no API keys, no network, no secrets.

## Files

- `idea.md` — problem statement and build verdict
- `isbn_organizer/__init__.py` — package version
- `isbn_organizer/__main__.py` — `python3 -m isbn_organizer` entry point
- `isbn_organizer/isbn.py` — ISBN-10/ISBN-13 validation (check digits)
- `isbn_organizer/storage.py` — local JSON load/save/add/remove
- `isbn_organizer/cli.py` — argparse CLI: add, list, show, remove, export
- `tests/test_isbn.py` — 18 pytest cases: validation, storage, duplicates
- `README.md` — usage with copy-paste commands, credit to Asdale Dynamics, LLC
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC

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

## Verification results

- `python3 -m pytest`: 18 passed
- End-to-end CLI exercised: add (2 entries), list, show, export CSV, export
  JSON, remove, and invalid-ISBN rejection (`exit=1`, error printed to stderr)
- No test data files committed; temp verification files kept in /tmp only

## Known gaps

- No installed console script; invoked via `python3 -m isbn_organizer`
- Duplicate detection is by exact normalized ISBN only
- One data file at a time, selected with `--data`
- Export overwrites the output file without confirmation
