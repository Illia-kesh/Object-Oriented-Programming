"""Tests for task 9.8."""
import pytest

from task_9_8_interval import InvariantError, Interval


def test_basic_behaviour():
    interval = Interval(1, 5)
    assert interval.length() == 4
    assert interval.contains(1) and interval.contains(5)
    assert not interval.contains(6)


def test_point_interval_is_allowed():
    assert Interval(3, 3).length() == 0


@pytest.mark.parametrize("low,high", [
    (5, 1), ("a", 2), (1, None), (True, 2), (float("nan"), 1),
    (0, float("inf")),
])
def test_invalid_construction(low, high):
    with pytest.raises(InvariantError):
        Interval(low, high)


def test_setters_keep_the_invariant():
    interval = Interval(1, 5)
    with pytest.raises(InvariantError):
        interval.set_low(9)
    with pytest.raises(InvariantError):
        interval.set_high(0)
    assert (interval.low, interval.high) == (1, 5)


def test_valid_setters():
    interval = Interval(1, 5)
    interval.set_low(2)
    interval.set_high(8)
    assert (interval.low, interval.high) == (2, 8)


def test_bounds_are_read_only():
    with pytest.raises(AttributeError):
        Interval(1, 2).low = 0
