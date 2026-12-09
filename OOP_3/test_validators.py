"""Tests for the shared validators."""
import pytest

from validators import (
    require_in_range, require_int, require_number, require_positive,
    require_positive_int, require_text,
)

NOT_NUMBERS = ["1", None, True, float("nan"), float("inf")]


def test_require_text_strips():
    assert require_text("  hi  ", "x") == "hi"


@pytest.mark.parametrize("bad", ["", "   ", None, 5])
def test_require_text_rejects(bad):
    with pytest.raises(ValueError):
        require_text(bad, "x")


@pytest.mark.parametrize("bad", NOT_NUMBERS)
def test_require_number_rejects(bad):
    with pytest.raises(ValueError):
        require_number(bad, "x")


def test_require_positive():
    assert require_positive(0.5, "x") == 0.5
    for bad in (0, -1):
        with pytest.raises(ValueError):
            require_positive(bad, "x")


def test_integers():
    assert require_int(3, "x") == 3
    assert require_positive_int(1, "x") == 1
    for bad in (1.5, True, "1"):
        with pytest.raises(ValueError):
            require_int(bad, "x")
    with pytest.raises(ValueError):
        require_positive_int(0, "x")


def test_range_is_inclusive():
    assert require_in_range(0, "x", (0, 10)) == 0
    assert require_in_range(10, "x", (0, 10)) == 10
    for bad in (-1, 11):
        with pytest.raises(ValueError):
            require_in_range(bad, "x", (0, 10))
