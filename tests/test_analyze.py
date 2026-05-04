import pytest

from stringkit import analyze


def test_word_count():
    assert analyze.word_count("hello world foo") == 3
    assert analyze.word_count("") == 0
    assert analyze.word_count("  many   spaces ") == 2


def test_char_count():
    assert analyze.char_count("hello world") == 11
    assert analyze.char_count("hello world", include_whitespace=False) == 10


def test_line_count():
    assert analyze.line_count("") == 0
    assert analyze.line_count("one") == 1
    assert analyze.line_count("one\ntwo") == 2
    assert analyze.line_count("one\ntwo\n") == 2


def test_word_frequency():
    freq = analyze.word_frequency("the quick brown fox the lazy dog the")
    assert freq["the"] == 3
    assert freq["quick"] == 1


def test_word_frequency_case_sensitive():
    freq = analyze.word_frequency("Hello hello HELLO", lowercase=False)
    assert freq == {"Hello": 1, "hello": 1, "HELLO": 1}


@pytest.mark.parametrize(
    "value,expected",
    [
        ("racecar", True),
        ("A man a plan a canal Panama", True),
        ("hello", False),
        ("", True),
    ],
)
def test_is_palindrome(value, expected):
    assert analyze.is_palindrome(value) is expected


def test_levenshtein():
    assert analyze.levenshtein("kitten", "sitting") == 3
    assert analyze.levenshtein("", "abc") == 3
    assert analyze.levenshtein("abc", "abc") == 0
    assert analyze.levenshtein("abc", "") == 3


def test_similarity():
    assert analyze.similarity("abc", "abc") == 1.0
    assert analyze.similarity("", "") == 1.0
    assert 0 < analyze.similarity("kitten", "sitting") < 1
    assert analyze.similarity("abc", "xyz") == 0.0
