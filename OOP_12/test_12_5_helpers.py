"""Tests for task 12.5."""
import pytest

from task_12_5_calendar import Calendar
from task_12_5_stats import Stats
from task_12_5_text_tools import TextTools


def test_stats():
    assert Stats.mean([1, 2, 3, 6]) == 3
    assert Stats.median([5, 1, 3]) == 3
    assert Stats.median([4, 1, 3, 2]) == 2.5
    assert Stats.median([7]) == 7


def test_stats_reject_bad_input():
    for bad in ([], ["a"], [1, None]):
        with pytest.raises(ValueError):
            Stats.mean(bad)


def test_text_tools():
    assert TextTools.slugify("  Hello, World! 2026 ") == "hello-world-2026"
    assert TextTools.word_count("one  two\nthree") == 3
    assert TextTools.word_count("") == 0
    with pytest.raises(ValueError):
        TextTools.slugify("   ")
    with pytest.raises(ValueError):
        TextTools.word_count(None)


@pytest.mark.parametrize("year,leap", [
    (2000, True), (1900, False), (2024, True), (2023, False),
])
def test_leap_years(year, leap):
    assert Calendar.is_leap_year(year) is leap


def test_days_in_month():
    assert Calendar.days_in_month(2024, 2) == 29
    assert Calendar.days_in_month(2023, 2) == 28
    assert Calendar.days_in_month(2023, 1) == 31
    assert Calendar.days_in_month(2023, 12) == 31
    assert Calendar.days_in_month(2023, 4) == 30
    for month in (0, 13):
        with pytest.raises(ValueError):
            Calendar.days_in_month(2023, month)


def test_classes_have_no_overlap():
    assert not hasattr(Stats, "slugify")
    assert not hasattr(TextTools, "mean")
    assert not hasattr(Calendar, "median")
