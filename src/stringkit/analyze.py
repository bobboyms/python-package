"""Análise de strings."""

from __future__ import annotations

import re
from collections import Counter

from stringkit import _native_loader as _native

_WORDS = re.compile(r"\b\w+\b", re.UNICODE)


def word_count(text: str) -> int:
    return len(_WORDS.findall(text))


def char_count(text: str, include_whitespace: bool = True) -> int:
    if include_whitespace:
        return len(text)
    return sum(1 for c in text if not c.isspace())


def line_count(text: str) -> int:
    if not text:
        return 0
    return text.count("\n") + (0 if text.endswith("\n") else 1)


def word_frequency(text: str, lowercase: bool = True) -> dict[str, int]:
    words = _WORDS.findall(text.lower() if lowercase else text)
    return dict(Counter(words))


def is_palindrome(text: str, ignore_case: bool = True, ignore_non_alnum: bool = True) -> bool:
    s = text
    if ignore_non_alnum:
        s = "".join(c for c in s if c.isalnum())
    if ignore_case:
        s = s.casefold()
    return s == s[::-1]


def levenshtein(a: str, b: str) -> int:
    if _native.levenshtein is not None:
        return _native.levenshtein(a, b)
    return _levenshtein_py(a, b)


def _levenshtein_py(a: str, b: str) -> int:
    if a == b:
        return 0
    if len(a) < len(b):
        a, b = b, a
    if not b:
        return len(a)

    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            insert = current[j - 1] + 1
            delete = previous[j] + 1
            substitute = previous[j - 1] + (ca != cb)
            current.append(min(insert, delete, substitute))
        previous = current
    return previous[-1]


def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("hamming distance requires equal-length strings")
    if _native.hamming is not None:
        return _native.hamming(a, b)
    return sum(1 for ca, cb in zip(a, b, strict=True) if ca != cb)


def similarity(a: str, b: str) -> float:
    if not a and not b:
        return 1.0
    distance = levenshtein(a, b)
    return 1.0 - distance / max(len(a), len(b))
