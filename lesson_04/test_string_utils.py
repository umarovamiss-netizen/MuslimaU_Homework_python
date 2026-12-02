import pytest
from string_utils import StringUtils

utils = StringUtils()


@pytest.mark.parametrize("string, expected", [
    ("skypro", "Skypro"),
    ("Тест", "Тест"),
    ("123", "123"),
    ("", ""),
])
def test_capitalize(string, expected):
    assert utils.capitalize(string) == expected


@pytest.mark.parametrize("string, expected", [
    ("   skypro", "skypro"),
    ("Тест", "Тест"),
    ("", ""),
    (" ", ""),
    ("  123", "123"),
])
def test_trim(string, expected):
    assert utils.trim(string) == expected


@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "S", True),
    ("SkyPro", "U", False),
    ("Тест", "е", True),
    ("123", "2", True),
    ("", "a", False),
    (" ", " ", True),
])
def test_contains(string, symbol, expected):
    assert utils.contains(string, symbol) == expected


@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("Тест", "е", "Тст"),
    ("123", "2", "13"),
    ("SkyPro", "X", "SkyPro"),
    ("", "a", ""),
])
def test_delete_symbol(string, symbol, expected):
    assert utils.delete_symbol(string, symbol) == expected
