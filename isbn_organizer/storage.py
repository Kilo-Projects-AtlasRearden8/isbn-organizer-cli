"""Local JSON storage for book identifier entries."""

from __future__ import annotations

import json
import os
from typing import Any

DEFAULT_DATA_FILE = "isbn_organizer.json"


class StorageError(Exception):
    """Raised when the data file cannot be read or written."""


def load_books(data_file: str = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    """Load all book entries from the JSON data file.

    Returns an empty list when the file does not exist yet.
    """
    if not os.path.exists(data_file):
        return []
    try:
        with open(data_file, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise StorageError(f"Cannot read {data_file}: {exc}") from exc
    if not isinstance(data, list):
        raise StorageError(f"{data_file} does not contain a JSON list")
    return [entry for entry in data if isinstance(entry, dict)]


def save_books(books: list[dict[str, Any]], data_file: str = DEFAULT_DATA_FILE) -> None:
    """Write all book entries to the JSON data file."""
    try:
        with open(data_file, "w", encoding="utf-8") as handle:
            json.dump(books, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    except OSError as exc:
        raise StorageError(f"Cannot write {data_file}: {exc}") from exc


def find_book(books: list[dict[str, Any]], isbn: str) -> int | None:
    """Return the index of the entry with the given ISBN, or None."""
    for index, entry in enumerate(books):
        if entry.get("isbn") == isbn:
            return index
    return None


def add_book(
    books: list[dict[str, Any]],
    isbn: str,
    title: str,
    fmt: str,
    imprint: str,
    link: str,
) -> list[dict[str, Any]]:
    """Add a book entry, returning a new list (duplicates rejected)."""
    if find_book(books, isbn) is not None:
        raise ValueError(f"ISBN already tracked: {isbn}")
    entry = {
        "isbn": isbn,
        "title": title,
        "format": fmt,
        "imprint": imprint,
        "purchase_link": link,
    }
    return books + [entry]


def remove_book(books: list[dict[str, Any]], isbn: str) -> list[dict[str, Any]]:
    """Remove the entry with the given ISBN, returning a new list."""
    index = find_book(books, isbn)
    if index is None:
        raise ValueError(f"ISBN not tracked: {isbn}")
    return books[:index] + books[index + 1 :]
