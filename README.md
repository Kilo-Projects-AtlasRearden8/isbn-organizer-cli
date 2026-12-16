# ISBN Organizer CLI

A tiny, local-first Python CLI for tracking book identifiers: ISBN, title,
format, imprint, and purchase links. Data lives in a local JSON file — no
accounts, no API keys, no network required.

Built and maintained by **Asdale Dynamics, LLC** (Indiana), the indie
publishing and beginner-friendly AI education label of Dylan Asdale, author
of *The Massive AI Manual* (dylanasdale.github.io).

## Why

Self-published authors and small presses juggle ISBNs across emails,
spreadsheets, and retailer dashboards. Editions get mixed up, purchase links
go to the wrong format, and money is wasted re-buying identifiers. This tool
keeps one validated local list and exports it to JSON or CSV whenever you
need it.

## Requirements

Python 3.8+. Standard library only — nothing to install.

## Usage

Run from the repository folder:

```sh
python3 -m isbn_organizer --version
```

Add a book (ISBN-10 or ISBN-13; check digits are validated on entry):

```sh
python3 -m isbn_organizer add \
  --isbn 978-1-4028-9462-6 \
  --title "The Massive AI Manual" \
  --format paperback \
  --imprint "Asdale Dynamics" \
  --link "https://dylanasdale.github.io"
```

List every tracked entry:

```sh
python3 -m isbn_organizer list
```

Show one ISBN:

```sh
python3 -m isbn_organizer show --isbn 9781402894626
```

Remove an ISBN:

```sh
python3 -m isbn_organizer remove --isbn 9781402894626
```

Export to JSON or CSV:

```sh
python3 -m isbn_organizer export --format json --output books.json
python3 -m isbn_organizer export --format csv --output books.csv
```

Use a different data file (defaults to `isbn_organizer.json` in the current
folder):

```sh
python3 -m isbn_organizer --data my_library.json add --isbn ... --title ... --format ... --imprint ... --link ...
```

## Data

Entries are stored as JSON:

```json
[
  {
    "isbn": "9781402894626",
    "title": "The Massive AI Manual",
    "format": "paperback",
    "imprint": "Asdale Dynamics",
    "purchase_link": "https://dylanasdale.github.io"
  }
]
```

## Tests

```sh
python3 -m pytest
```

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credit

Created by Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical tools for authors and small businesses.
