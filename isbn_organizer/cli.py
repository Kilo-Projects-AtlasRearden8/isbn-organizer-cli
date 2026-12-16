"""Command-line interface for the ISBN Organizer."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from typing import Any, Sequence

from . import __version__
from . import isbn as isbn_mod
from .storage import (
    DEFAULT_DATA_FILE,
    StorageError,
    add_book,
    find_book,
    load_books,
    remove_book,
    save_books,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="isbn-organizer",
        description="Local-first CLI for tracking book ISBNs, titles, formats, imprints, and purchase links.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "--data",
        default=DEFAULT_DATA_FILE,
        help=f"Path to the local JSON data file (default: {DEFAULT_DATA_FILE})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new book entry")
    add_p.add_argument("--isbn", required=True)
    add_p.add_argument("--title", required=True)
    add_p.add_argument("--format", required=True, dest="fmt")
    add_p.add_argument("--imprint", required=True)
    add_p.add_argument("--link", required=True, dest="link")

    sub.add_parser("list", help="List all tracked book entries")

    show_p = sub.add_parser("show", help="Show details for one ISBN")
    show_p.add_argument("--isbn", required=True)

    remove_p = sub.add_parser("remove", help="Remove a tracked ISBN")
    remove_p.add_argument("--isbn", required=True)

    export_p = sub.add_parser("export", help="Export entries to JSON or CSV")
    export_p.add_argument(
        "--format", required=True, choices=["json", "csv"], dest="out_format"
    )
    export_p.add_argument("--output", required=True)

    return parser


def cmd_add(args: argparse.Namespace) -> int:
    try:
        normalized = isbn_mod.normalize_isbn(args.isbn)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    for field_name, value in (
        ("title", args.title),
        ("format", args.fmt),
        ("imprint", args.imprint),
        ("link", args.link),
    ):
        if not value or not value.strip():
            print(f"error: {field_name} must not be empty", file=sys.stderr)
            return 1
    books = load_books(args.data)
    try:
        books = add_book(
            books, normalized, args.title.strip(), args.fmt.strip(),
            args.imprint.strip(), args.link.strip(),
        )
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    save_books(books, args.data)
    print(f"added: {normalized} - {args.title.strip()}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    books = load_books(args.data)
    if not books:
        print("no entries tracked yet")
        return 0
    for entry in books:
        print(
            f"{entry.get('isbn','')} | {entry.get('title','')} | "
            f"{entry.get('format','')} | {entry.get('imprint','')} | "
            f"{entry.get('purchase_link','')}"
        )
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    books = load_books(args.data)
    try:
        normalized = isbn_mod.normalize_isbn(args.isbn)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    index = find_book(books, normalized)
    if index is None:
        print(f"error: ISBN not tracked: {normalized}", file=sys.stderr)
        return 1
    entry = books[index]
    for key in ("isbn", "title", "format", "imprint", "purchase_link"):
        print(f"{key}: {entry.get(key, '')}")
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    try:
        normalized = isbn_mod.normalize_isbn(args.isbn)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    books = load_books(args.data)
    try:
        books = remove_book(books, normalized)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    save_books(books, args.data)
    print(f"removed: {normalized}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    books = load_books(args.data)
    if args.out_format == "json":
        text = json.dumps(books, indent=2, ensure_ascii=False)
    else:
        rows = []
        for entry in books:
            rows.append(
                {
                    "isbn": entry.get("isbn", ""),
                    "title": entry.get("title", ""),
                    "format": entry.get("format", ""),
                    "imprint": entry.get("imprint", ""),
                    "purchase_link": entry.get("purchase_link", ""),
                }
            )
        out = io.StringIO()
        writer = csv.DictWriter(
            out, fieldnames=["isbn", "title", "format", "imprint", "purchase_link"]
        )
        writer.writeheader()
        writer.writerows(rows)
        text = out.getvalue()
    try:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text)
            if not text.endswith("\n"):
                handle.write("\n")
    except OSError as exc:
        print(f"error: cannot write {args.output}: {exc}", file=sys.stderr)
        return 1
    print(f"exported {len(books)} entries to {args.output}")
    return 0


COMMANDS = {
    "add": cmd_add,
    "list": cmd_list,
    "show": cmd_show,
    "remove": cmd_remove,
    "export": cmd_export,
}


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return COMMANDS[args.command](args)
    except StorageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
