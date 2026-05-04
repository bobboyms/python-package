import pytest

from stringkit import case


@pytest.mark.parametrize(
    "value,expected",
    [
        ("HelloWorld", "hello_world"),
        ("hello-world", "hello_world"),
        ("hello world foo", "hello_world_foo"),
        ("HTTPServer", "http_server"),
        ("alreadysnake", "alreadysnake"),
        ("", ""),
        ("  spaced  out  ", "spaced_out"),
    ],
)
def test_snake_case(value, expected):
    assert case.snake_case(value) == expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("hello world", "hello-world"),
        ("HelloWorld", "hello-world"),
        ("foo_bar_baz", "foo-bar-baz"),
    ],
)
def test_kebab_case(value, expected):
    assert case.kebab_case(value) == expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("hello world", "helloWorld"),
        ("HelloWorld", "helloWorld"),
        ("foo_bar_baz", "fooBarBaz"),
        ("", ""),
    ],
)
def test_camel_case(value, expected):
    assert case.camel_case(value) == expected


@pytest.mark.parametrize(
    "value,expected",
    [
        ("hello world", "HelloWorld"),
        ("foo_bar", "FooBar"),
        ("already-pascal", "AlreadyPascal"),
    ],
)
def test_pascal_case(value, expected):
    assert case.pascal_case(value) == expected


def test_constant_case():
    assert case.constant_case("hello world") == "HELLO_WORLD"
    assert case.constant_case("HelloWorld") == "HELLO_WORLD"


def test_title_case():
    assert case.title_case("hello world") == "Hello World"
    assert case.title_case("foo-bar_baz") == "Foo Bar Baz"


def test_swap_case():
    assert case.swap_case("Hello World") == "hELLO wORLD"
