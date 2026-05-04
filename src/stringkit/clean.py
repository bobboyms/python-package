"""Limpeza e normalização de strings."""

from __future__ import annotations

import re
import unicodedata

_WHITESPACE = re.compile(r"\s+")
_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def collapse_whitespace(text: str) -> str:
    return _WHITESPACE.sub(" ", text).strip()


def remove_punctuation(text: str) -> str:
    return "".join(c for c in text if c.isalnum() or c.isspace())


def keep_digits(text: str) -> str:
    return "".join(c for c in text if c.isdigit())


def keep_letters(text: str) -> str:
    return "".join(c for c in text if c.isalpha())


def slugify(text: str, separator: str = "-") -> str:
    base = strip_accents(text).lower()
    cleaned = _NON_ALNUM.sub(separator, base)
    return cleaned.strip(separator)


def remove_emojis(text: str) -> str:
    return "".join(c for c in text if not unicodedata.category(c).startswith("So"))
