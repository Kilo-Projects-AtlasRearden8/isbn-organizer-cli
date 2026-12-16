"""ISBN validation utilities (ISBN-10 and ISBN-13).

Pure standard-library helpers. No network, no API keys.
"""


def clean_isbn(value: str) -> str:
    """Return the ISBN with hyphens and spaces stripped, uppercased."""
    return value.strip().replace("-", "").replace(" ", "").upper()


def is_valid_isbn13(raw: str) -> bool:
    """Validate an ISBN-13 using its check digit."""
    isbn = clean_isbn(raw)
    if len(isbn) != 13 or not isbn.isdigit():
        return False
    total = 0
    for i, ch in enumerate(isbn):
        digit = int(ch)
        total += digit if i % 2 == 0 else digit * 3
    return total % 10 == 0


def is_valid_isbn10(raw: str) -> bool:
    """Validate an ISBN-10 using its check digit (X allowed as 10)."""
    isbn = clean_isbn(raw)
    if len(isbn) != 10:
        return False
    if not isbn[:-1].isdigit():
        return False
    last = isbn[-1]
    if last not in "0123456789X":
        return False
    total = 0
    for i in range(9):
        total += (10 - i) * int(isbn[i])
    total += 10 if last == "X" else int(last)
    return total % 11 == 0


def is_valid_isbn(raw: str) -> bool:
    """Return True if the value is a valid ISBN-10 or ISBN-13."""
    if not raw or not raw.strip():
        return False
    return is_valid_isbn10(raw) or is_valid_isbn13(raw)


def normalize_isbn(raw: str) -> str:
    """Return the cleaned ISBN, or raise ValueError if invalid."""
    isbn = clean_isbn(raw)
    if not is_valid_isbn(raw):
        raise ValueError(f"Invalid ISBN: {raw!r}")
    return isbn
