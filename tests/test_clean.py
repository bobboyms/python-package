import pytest

from stringkit import clean


def test_strip_accents():
    assert clean.strip_accents("Olá, Café!") == "Ola, Cafe!"
    assert clean.strip_accents("naïve façade") == "naive facade"


def test_collapse_whitespace():
    assert clean.collapse_whitespace("  hello   world\n\tfoo  ") == "hello world foo"
    assert clean.collapse_whitespace("") == ""


def test_remove_punctuation():
    assert clean.remove_punctuation("Hello, world!") == "Hello world"
    assert clean.remove_punctuation("a-b_c.d") == "abcd"


def test_keep_digits():
    assert clean.keep_digits("abc123def456") == "123456"
    assert clean.keep_digits("no digits") == ""


def test_keep_letters():
    assert clean.keep_letters("abc123def") == "abcdef"


@pytest.mark.parametrize(
    "value,expected",
    [
        ("Olá, Mundo!", "ola-mundo"),
        ("  Hello   World  ", "hello-world"),
        ("Café com Leite 2026", "cafe-com-leite-2026"),
        ("", ""),
        ("---", ""),
    ],
)
def test_slugify(value, expected):
    assert clean.slugify(value) == expected


def test_slugify_custom_separator():
    assert clean.slugify("Hello World", separator="_") == "hello_world"


def test_remove_emojis():
    assert clean.remove_emojis("hello 🌍 world 🚀") == "hello  world "
    assert clean.remove_emojis("plain text") == "plain text"
