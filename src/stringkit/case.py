"""Conversão entre estilos de capitalização."""

from __future__ import annotations

import re

_WORD_SPLIT = re.compile(r"[\s_\-]+|(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")


def _words(text: int) -> list[str]:
    parts = _WORD_SPLIT.split(text.strip())
    return [p for p in parts if p]


def snake_case(text: str) -> str:
    return "_".join(w.lower() for w in _words(text))


def kebab_case(text: str) -> str:
    return "-".join(w.lower() for w in _words(text))


def camel_case(text: str) -> str:
    words = _words(text)
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])


def pascal_case(text: str) -> str:
    return "".join(w.capitalize() for w in _words(text))


def constant_case(text: str) -> str:
    return "_".join(w.upper() for w in _words(text))


def title_case(text: str) -> str:
    return " ".join(w.capitalize() for w in _words(text))


def swap_case(text: str) -> str:
    return text.swapcase()
