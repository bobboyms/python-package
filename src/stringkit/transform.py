"""Transformações de strings."""

from __future__ import annotations


def truncate(text: str, length: int, suffix: str = "...") -> str:
    if length < 0:
        raise ValueError("length must be non-negative")
    if len(text) <= length:
        return text
    if length <= len(suffix):
        return suffix[:length]
    return text[: length - len(suffix)] + suffix


def reverse(text: str) -> str:
    return text[::-1]


def mask(text: str, visible_start: int = 0, visible_end: int = 0, char: str = "*") -> str:
    if visible_start < 0 or visible_end < 0:
        raise ValueError("visible_start and visible_end must be non-negative")
    if visible_start + visible_end >= len(text):
        return text
    middle = char * (len(text) - visible_start - visible_end)
    return text[:visible_start] + middle + (text[-visible_end:] if visible_end else "")


def repeat(text: str, times: int, separator: str = "") -> str:
    if times < 0:
        raise ValueError("times must be non-negative")
    return separator.join([text] * times)


def pad_left(text: str, width: int, char: str = " ") -> str:
    return text.rjust(width, char)


def pad_right(text: str, width: int, char: str = " ") -> str:
    return text.ljust(width, char)


def pad_center(text: str, width: int, char: str = " ") -> str:
    return text.center(width, char)


def ensure_prefix(text: str, prefix: str) -> str:
    return text if text.startswith(prefix) else prefix + text


def ensure_suffix(text: str, suffix: str) -> str:
    return text if text.endswith(suffix) else text + suffix


def remove_prefix(text: str, prefix: str) -> str:
    return text[len(prefix) :] if text.startswith(prefix) else text


def remove_suffix(text: str, suffix: str) -> str:
    return text[: -len(suffix)] if suffix and text.endswith(suffix) else text
