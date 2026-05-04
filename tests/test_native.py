import pytest

from stringkit import _native_loader as native
from stringkit.analyze import _levenshtein_py, hamming, levenshtein

pytestmark = pytest.mark.skipif(not native.HAS_NATIVE, reason="C extension not built")


@pytest.mark.parametrize(
    "a,b",
    [
        ("", ""),
        ("abc", ""),
        ("", "abc"),
        ("abc", "abc"),
        ("kitten", "sitting"),
        ("flaw", "lawn"),
        ("intention", "execution"),
        ("Olá", "ola"),
        ("café", "cafe"),
        ("a" * 200, "a" * 199 + "b"),
    ],
)
def test_levenshtein_matches_python(a, b):
    assert native.levenshtein(a, b) == _levenshtein_py(a, b)


def test_levenshtein_uses_native():
    assert levenshtein("kitten", "sitting") == 3


def test_levenshtein_type_check():
    with pytest.raises(TypeError):
        native.levenshtein("abc", 123)


def test_hamming_basic():
    assert native.hamming("karolin", "kathrin") == 3
    assert native.hamming("", "") == 0
    assert native.hamming("abc", "abc") == 0


def test_hamming_unicode():
    assert native.hamming("café", "cafê") == 1


def test_hamming_length_mismatch_native():
    with pytest.raises(ValueError):
        native.hamming("abc", "abcd")


def test_hamming_wrapper_length_mismatch():
    with pytest.raises(ValueError):
        hamming("abc", "abcd")


def test_count_char():
    assert native.count_char("hello world", "l") == 3
    assert native.count_char("abc", "z") == 0
    assert native.count_char("", "a") == 0
    assert native.count_char("ééé", "é") == 3


def test_count_char_requires_single_char():
    with pytest.raises(ValueError):
        native.count_char("hello", "ab")


def test_reverse_native():
    assert native.reverse("abc") == "cba"
    assert native.reverse("") == ""
    assert native.reverse("a") == "a"
    assert native.reverse("Olá 🌍") == "🌍 álO"


def test_reverse_type_check():
    with pytest.raises(TypeError):
        native.reverse(123)
