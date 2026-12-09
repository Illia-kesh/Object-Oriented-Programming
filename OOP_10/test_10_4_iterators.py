"""Tests for task 10.4."""
import pytest

from task_10_4_countdown import Countdown
from task_10_4_fibonacci import Fibonacci


def test_fibonacci_values():
    assert list(Fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8]
    assert list(Fibonacci(0)) == []


def test_fibonacci_is_exhausted_after_one_pass():
    fib = Fibonacci(3)
    assert list(fib) == [0, 1, 1]
    assert list(fib) == []
    with pytest.raises(StopIteration):
        next(fib)


def test_fibonacci_is_its_own_iterator():
    fib = Fibonacci(3)
    assert iter(fib) is fib


def test_countdown_can_be_repeated():
    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]


def test_countdown_passes_are_independent():
    countdown = Countdown(3)
    first, second = iter(countdown), iter(countdown)
    assert next(first) == 3
    assert next(first) == 2
    assert next(second) == 3


def test_empty_countdown_and_length():
    assert list(Countdown(0)) == []
    assert len(Countdown(4)) == 4


@pytest.mark.parametrize("bad", [-1, 1.5, "3", None, True])
def test_invalid_n(bad):
    with pytest.raises(ValueError):
        Fibonacci(bad)
    with pytest.raises(ValueError):
        Countdown(bad)
