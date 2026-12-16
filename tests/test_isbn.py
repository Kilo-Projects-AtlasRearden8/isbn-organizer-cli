"""Tests for ISBN validation and entry handling."""

import json
import os
import tempfile

import pytest

from isbn_organizer import isbn
from isbn_organizer.storage import add_book, load_books, remove_book, save_books


class TestCleanIsbn:
    def test_strips_hyphens_and_spaces(self):
        assert isbn.clean_isbn("978-1-4028-9462-6") == "9781402894626"
        assert isbn.clean_isbn(" 0 306 40615 2 ") == "0306406152"

    def test_uppercases_x(self):
        assert isbn.clean_isbn("0-306-40615-x") == "030640615X"


class TestIsbn13:
    valid = "9781402894626"
    invalid = "9781402894627"

    def test_valid_isbn13(self):
        assert isbn.is_valid_isbn13(self.valid) is True

    def test_invalid_check_digit(self):
        assert isbn.is_valid_isbn13(self.invalid) is False

    def test_wrong_length(self):
        assert isbn.is_valid_isbn13("978140289462") is False
        assert isbn.is_valid_isbn13("97814028946266") is False

    def test_non_digits_rejected(self):
        assert isbn.is_valid_isbn13("978140289462X") is False


class TestIsbn10:
    valid = "0306406152"
    invalid = "0306406153"

    def test_valid_isbn10(self):
        assert isbn.is_valid_isbn10(self.valid) is True

    def test_invalid_check_digit(self):
        assert isbn.is_valid_isbn10(self.invalid) is False

    def test_isbn10_with_x(self):
        assert isbn.is_valid_isbn10("080442957X") is True

    def test_wrong_length(self):
        assert isbn.is_valid_isbn10("030640615") is False


class TestIsValidIsbn:
    def test_accepts_isbn10_and_isbn13(self):
        assert isbn.is_valid_isbn("0306406152") is True
        assert isbn.is_valid_isbn("9781402894626") is True

    def test_rejects_garbage(self):
        assert isbn.is_valid_isbn("not-an-isbn") is False
        assert isbn.is_valid_isbn("") is False
        assert isbn.is_valid_isbn("   ") is False
        assert isbn.is_valid_isbn("123") is False


class TestNormalizeIsbn:
    def test_returns_cleaned_isbn(self):
        assert isbn.normalize_isbn("978-1-4028-9462-6") == "9781402894626"

    def test_raises_on_invalid(self):
        with pytest.raises(ValueError):
            isbn.normalize_isbn("not-an-isbn")


class TestStorageAdd:
    def test_adds_entry(self):
        books = []
        books = add_book(
            books, "9781402894626", "The Massive AI Manual",
            "paperback", "Asdale Dynamics", "https://example.com/book",
        )
        assert len(books) == 1
        assert books[0]["isbn"] == "9781402894626"
        assert books[0]["title"] == "The Massive AI Manual"
        assert books[0]["format"] == "paperback"
        assert books[0]["imprint"] == "Asdale Dynamics"
        assert books[0]["purchase_link"] == "https://example.com/book"

    def test_rejects_duplicate_isbn(self):
        books = [
            {
                "isbn": "9781402894626",
                "title": "The Massive AI Manual",
                "format": "paperback",
                "imprint": "Asdale Dynamics",
                "purchase_link": "https://example.com/book",
            }
        ]
        with pytest.raises(ValueError, match="already tracked"):
            add_book(
                books, "9781402894626", "Other", "ebook", "Imprint",
                "https://example.com/other",
            )
        assert len(books) == 1


class TestStorageRemove:
    def test_removes_entry(self):
        books = [
            {
                "isbn": "9781402894626",
                "title": "The Massive AI Manual",
                "format": "paperback",
                "imprint": "Asdale Dynamics",
                "purchase_link": "https://example.com/book",
            },
            {
                "isbn": "0306406152",
                "title": "Other Book",
                "format": "hardcover",
                "imprint": "Other Press",
                "purchase_link": "https://example.com/other",
            },
        ]
        books = remove_book(books, "9781402894626")
        assert len(books) == 1
        assert books[0]["isbn"] == "0306406152"

    def test_raises_on_missing_isbn(self):
        with pytest.raises(ValueError, match="not tracked"):
            remove_book([], "9781402894626")


class TestStorageRoundTrip:
    def test_save_and_load_preserves_entries(self):
        books = [
            {
                "isbn": "9781402894626",
                "title": "The Massive AI Manual",
                "format": "paperback",
                "imprint": "Asdale Dynamics",
                "purchase_link": "https://dylanasdale.github.io",
            }
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "books.json")
            save_books(books, path)
            loaded = load_books(path)
            assert loaded == books
            with open(path, "r", encoding="utf-8") as handle:
                raw = json.load(handle)
            assert isinstance(raw, list)
            assert raw[0]["isbn"] == "9781402894626"

    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "does_not_exist.json")
            assert load_books(path) == []
