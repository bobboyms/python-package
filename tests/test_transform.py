import pytest

from stringkit import transform


def test_truncate_shorter_than_length():
    assert transform.truncate("hello", 10) == "hello"


def test_truncate_with_default_suffix():
    assert transform.truncate("hello world", 8) == "hello..."


def test_truncate_custom_suffix():
    assert transform.truncate("hello world", 8, suffix="…") == "hello w…"


def test_truncate_length_smaller_than_suffix():
    assert transform.truncate("hello world", 2) == ".."


def test_truncate_negative_raises():
    with pytest.raises(ValueError):
        transform.truncate("foo", -1)


def test_reverse():
    assert transform.reverse("abc") == "cba"
    assert transform.reverse("") == ""


def test_mask_default():
    assert transform.mask("1234567890", 2, 2) == "12******90"


def test_mask_no_visible():
    assert transform.mask("secret") == "******"


def test_mask_visible_exceeds_length():
    assert transform.mask("hi", 5, 5) == "hi"


def test_mask_negative_raises():
    with pytest.raises(ValueError):
        transform.mask("foo", -1, 0)


def test_repeat():
    assert transform.repeat("ab", 3) == "ababab"
    assert transform.repeat("ab", 3, separator="-") == "ab-ab-ab"
    assert transform.repeat("x", 0) == ""


def test_repeat_negative_raises():
    with pytest.raises(ValueError):
        transform.repeat("x", -1)


def test_padding():
    assert transform.pad_left("7", 3, "0") == "007"
    assert transform.pad_right("7", 3, "0") == "700"
    assert transform.pad_center("7", 5, "-") == "--7--"


def test_ensure_prefix():
    assert transform.ensure_prefix("foo", "pre_") == "pre_foo"
    assert transform.ensure_prefix("pre_foo", "pre_") == "pre_foo"


def test_ensure_suffix():
    assert transform.ensure_suffix("foo", ".txt") == "foo.txt"
    assert transform.ensure_suffix("foo.txt", ".txt") == "foo.txt"


def test_remove_prefix():
    assert transform.remove_prefix("pre_foo", "pre_") == "foo"
    assert transform.remove_prefix("foo", "pre_") == "foo"


def test_remove_suffix():
    assert transform.remove_suffix("foo.txt", ".txt") == "foo"
    assert transform.remove_suffix("foo", ".txt") == "foo"
    assert transform.remove_suffix("foo", "") == "foo"
