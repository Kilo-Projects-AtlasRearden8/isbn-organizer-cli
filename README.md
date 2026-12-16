# ISBN Organizer CLI

A small, local-first tool for keeping track of your book identifiers:
ISBN, title, format, imprint, and purchase links. Everything stays on your
computer in a plain JSON file — no accounts, no API keys, and no internet
connection needed.

Built by **Asdale Dynamics, LLC** (Indiana), the indie publishing and
beginner-friendly AI education label of Dylan Asdale — a registered nurse
turned AI author. Dylan wrote *The Massive AI Manual* and runs the hub site
dylanasdale.github.io, where he explains AI "like a friend would": plain
English, step by step, never condescending.

This tool was born from a real frustration: Dylan publishes *The Massive AI
Manual* in paperback, hardcover, and ebook editions, each with its own ISBN
and imprint. When updating his hub site, he used to dig through old emails
and spreadsheets just to find which ISBN belonged to which edition — and more
than once a purchase link pointed to the wrong format. This CLI keeps one
validated local list so that never happens again.

## Who this is for

Self-published authors, micro-publishers, and anyone managing more than one
edition of a book. If you track ISBNs in emails, spreadsheets, or retailer
dashboards and you're tired of mismatched editions and broken purchase links,
this is for you.

It's deliberately tiny and beginner-friendly: no setup, no sign-up, nothing
to install beyond Python itself.

## Requirements

Python 3.8 or newer. That's it — the standard library only, nothing to
install.

## Usage

Run every command from the folder where you cloned this project.

### Check the version

```sh
python3 -m isbn_organizer --version
```

### Add a book

ISBN-10 and ISBN-13 both work, with or without hyphens. The check digit is
validated automatically, so a typo won't silently get saved.

```sh
python3 -m isbn_organizer add \
  --isbn 978-1-4028-9462-6 \
  --title "The Massive AI Manual" \
  --format paperback \
  --imprint "Asdale Dynamics" \
  --link "https://dylanasdale.github.io"
```

You should see:

```text
added: 9781402894626 - The Massive AI Manual
```

### List all tracked books

```sh
python3 -m isbn_organizer list
```

### Look up one ISBN

```sh
python3 -m isbn_organizer show --isbn 9781402894626
```

### Remove a book

```sh
python3 -m isbn_organizer remove --isbn 9781402894626
```

### Export your list

Export to JSON or CSV whenever you need a backup or a copy for your website,
newsletter, or retailer dashboard:

```sh
python3 -m isbn_organizer export --format json --output books.json
python3 -m isbn_organizer export --format csv --output books.csv
```

### Use a different data file

By default entries live in `isbn_organizer.json` in the current folder. Use
`--data` to keep separate libraries:

```sh
python3 -m isbn_organizer --data my_library.json add \
  --isbn ... --title ... --format ... --imprint ... --link ...
```

## What each field means

| Field | What to put here |
|-------|------------------|
| ISBN | The book's ISBN-10 or ISBN-13 (hyphens optional) |
| title | The book's title |
| format | paperback, hardcover, ebook, etc. |
| imprint | The publisher/imprint name |
| purchase link | Where readers can buy that edition |

## Data format

Entries are stored as JSON, one entry per book:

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

You can open, edit, or back up this file yourself at any time — it's just
plain text on your machine.

## Tests

```sh
python3 -m pytest
```

The suite validates ISBN-10 and ISBN-13 check digits, rejects bad input,
and confirms that duplicate ISBNs can't be added twice.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credit

Created by Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical tools for authors and small businesses. Dylan Asdale, founder.
