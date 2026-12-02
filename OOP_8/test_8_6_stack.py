"""Tests for task 8.6."""
import pytest

from task_8_6_stack import Stack

LIST_METHODS = [
    "append", "insert", "sort", "extend", "remove", "reverse", "clear",
]


def test_last_in_first_out():
    stack = Stack()
    stack.push(1)
    stack.push("two")
    stack.push([3])
    assert stack.size() == 3
    assert [stack.pop(), stack.pop(), stack.pop()] == [[3], "two", 1]
    assert stack.size() == 0


def test_peek_does_not_remove():
    stack = Stack()
    stack.push(10)
    assert stack.peek() == 10
    assert stack.size() == 1


def test_empty_stack_errors():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()
    assert len(stack) == 0


@pytest.mark.parametrize("name", LIST_METHODS)
def test_list_methods_are_not_exposed(name):
    assert not hasattr(Stack(), name)


def test_stack_is_not_a_list_and_exposes_none():
    stack = Stack()
    public_values = [
        value for key, value in vars(stack).items()
        if not key.startswith("_")
    ]
    assert not isinstance(stack, list)
    assert not any(isinstance(value, list) for value in public_values)


def test_stacks_do_not_share_state():
    first, second = Stack(), Stack()
    first.push(1)
    assert second.size() == 0
