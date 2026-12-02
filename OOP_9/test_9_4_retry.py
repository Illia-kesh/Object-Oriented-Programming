"""Tests for task 9.4."""
import pytest

from task_9_4_retry import RetryError, RetryPolicy, retry


def flaky(failures):
    """Return a function that fails `failures` times, then succeeds."""
    state = {"calls": 0}

    def call():
        state["calls"] += 1
        if state["calls"] <= failures:
            raise ConnectionError("down")
        return "ok"

    call.state = state
    return call


def test_success_first_time():
    func = flaky(0)
    assert retry(func) == "ok"
    assert func.state["calls"] == 1


def test_success_after_failures():
    func = flaky(2)
    assert retry(func, RetryPolicy(attempts=3)) == "ok"
    assert func.state["calls"] == 3


def test_gives_up_and_chains_the_last_error():
    func = flaky(10)
    with pytest.raises(RetryError) as info:
        retry(func, RetryPolicy(attempts=3))
    assert func.state["calls"] == 3
    assert isinstance(info.value.__cause__, ConnectionError)


def test_unlisted_errors_propagate_immediately():
    def broken():
        raise KeyError("x")

    with pytest.raises(KeyError):
        retry(broken, RetryPolicy(errors=(ConnectionError,)))


def test_delay_is_used_between_attempts(monkeypatch):
    sleeps = []
    monkeypatch.setattr("time.sleep", sleeps.append)
    with pytest.raises(RetryError):
        retry(flaky(10), RetryPolicy(3, 0.5))
    assert sleeps == [0.5, 0.5]


@pytest.mark.parametrize("attempts,delay", [(0, 0), (-1, 0), (1, -1)])
def test_invalid_arguments(attempts, delay):
    with pytest.raises(ValueError):
        RetryPolicy(attempts, delay)
