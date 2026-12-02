"""Tests for task 9.7."""
import pytest

from task_9_7_contracts import ContractError, ensures, isqrt, requires
from task_9_7_stack import Stack


def test_isqrt_works():
    assert [isqrt(n) for n in (0, 1, 15, 16)] == [0, 1, 3, 4]


@pytest.mark.parametrize("bad", [-1, 2.5, "4", None])
def test_isqrt_precondition(bad):
    with pytest.raises(ContractError):
        isqrt(bad)


def test_postcondition_violation_is_reported():
    @ensures(lambda r: r > 0, "positive")
    def zero():
        return 0

    with pytest.raises(ContractError):
        zero()


def test_precondition_blocks_the_call():
    calls = []

    @requires(lambda x: x > 0, "x > 0")
    def record(x):
        calls.append(x)

    with pytest.raises(ContractError):
        record(-1)
    assert calls == []


def test_decorators_keep_metadata():
    assert isqrt.__name__ == "isqrt"
    assert "square root" in isqrt.__doc__


def test_stack_pop_contract():
    stack = Stack()
    with pytest.raises(ContractError):
        stack.pop()
    stack.push(1)
    assert stack.pop() == 1
    with pytest.raises(ContractError):
        stack.pop()
