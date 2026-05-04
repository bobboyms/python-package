import pytest

from stringkit import validate


@pytest.mark.parametrize(
    "value,expected",
    [
        ("", True),
        ("   ", True),
        ("\t\n", True),
        ("hello", False),
        (" hello ", False),
    ],
)
def test_is_blank(value, expected):
    assert validate.is_blank(value) is expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("user@example.com", True),
        ("user.name+tag@sub.example.co", True),
        ("not-an-email", False),
        ("missing@tld", False),
        ("@example.com", False),
        ("", False),
    ],
)
def test_is_email(value, expected):
    assert validate.is_email(value) is expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("https://example.com", True),
        ("http://sub.example.com/path?x=1", True),
        ("ftp://example.com", False),
        ("example.com", False),
        ("", False),
    ],
)
def test_is_url(value, expected):
    assert validate.is_url(value) is expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("550e8400-e29b-41d4-a716-446655440000", True),
        ("550E8400-E29B-41D4-A716-446655440000", True),
        ("not-a-uuid", False),
        ("550e8400-e29b-41d4-a716", False),
    ],
)
def test_is_uuid(value, expected):
    assert validate.is_uuid(value) is expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("123", True),
        ("-123", True),
        ("12.34", True),
        ("1.2.3", False),
        ("abc", False),
        ("", False),
    ],
)
def test_is_numeric(value, expected):
    assert validate.is_numeric(value) is expected


def test_is_alpha():
    assert validate.is_alpha("hello") is True
    assert validate.is_alpha("hello123") is False
    assert validate.is_alpha("") is False


def test_is_alphanumeric():
    assert validate.is_alphanumeric("hello123") is True
    assert validate.is_alphanumeric("hello 123") is False
    assert validate.is_alphanumeric("") is False
