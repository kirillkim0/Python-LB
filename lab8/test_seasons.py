from datetime import date
import pytest
from seasons import parse_date, calculate_minutes, convert_to_words


def test_parse_date():
    assert parse_date("1999-01-01") == date(1999, 1, 1)
    with pytest.raises(ValueError):
        parse_date("January 1, 1999")
    with pytest.raises(ValueError):
        parse_date("1999/01/01")


def test_calculate_minutes():
    assert calculate_minutes(date(2025, 1, 1), date(2026, 1, 1)) == 525600
    assert calculate_minutes(date(2024, 1, 1), date(2025, 1, 1)) == 527040
    with pytest.raises(ValueError):
        calculate_minutes(date(2027, 1, 1), date(2026, 1, 1))


def test_convert_to_words():
    assert convert_to_words(525600) == "Five hundred twenty-five thousand, six hundred"
    assert convert_to_words(1051200) == "One million, fifty-one thousand, two hundred"
