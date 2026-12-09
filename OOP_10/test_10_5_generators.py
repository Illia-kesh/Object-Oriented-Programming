"""Tests for task 10.5."""
import pytest

from task_10_5_generators import chunks, primes, take, windows


def counting_source(limit):
    """Yield 0..limit-1 and count how many items were produced."""
    state = {"produced": 0}

    def source():
        for value in range(limit):
            state["produced"] += 1
            yield value

    return source(), state


def test_chunks():
    assert list(chunks(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]
    assert list(chunks([], 3)) == []


def test_windows():
    assert list(windows([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(windows([1, 2], 3)) == []
    assert list(windows("abc", 3)) == [("a", "b", "c")]


def test_take_and_infinite_primes():
    assert list(take(primes(), 8)) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert list(take([1, 2], 5)) == [1, 2]
    assert list(take([1, 2], 0)) == []


def test_generators_are_lazy():
    source, state = counting_source(100)
    pipeline = chunks(source, 2)
    assert state["produced"] == 0
    assert next(pipeline) == [0, 1]
    assert state["produced"] == 2


def test_take_does_not_over_consume():
    source, state = counting_source(100)
    assert list(take(source, 3)) == [0, 1, 2]
    assert state["produced"] == 3
    zero, zero_state = counting_source(5)
    assert list(take(zero, 0)) == []
    assert zero_state["produced"] == 0


@pytest.mark.parametrize("bad", [0, -1, 1.5, True])
def test_invalid_sizes(bad):
    with pytest.raises(ValueError):
        list(chunks([1], bad))
    with pytest.raises(ValueError):
        list(windows([1], bad))
