"""Tests for task 10.8."""
import pytest

from task_10_8_model import Priority, Status, Task
from task_10_8_queries import by_status, next_task


def test_advance_walks_through_the_statuses():
    task = Task("Write", Priority.LOW)
    assert task.status is Status.TODO
    task.advance()
    assert task.status is Status.DOING
    task.advance()
    assert task.status is Status.DONE
    with pytest.raises(ValueError):
        task.advance()


def test_priority_compares_as_a_number():
    assert Priority.HIGH > Priority.LOW
    assert Priority.MEDIUM == 2


def test_by_status():
    todo, done = Task("a", Priority.LOW), Task("b", Priority.LOW)
    done.advance()
    done.advance()
    assert by_status([todo, done], Status.DONE) == [done]
    assert by_status([todo, done], Status.DOING) == []


def test_next_task_skips_finished_ones():
    high = Task("high", Priority.HIGH, Status.DONE)
    medium = Task("medium", Priority.MEDIUM)
    low = Task("low", Priority.LOW)
    assert next_task([low, high, medium]) is medium


def test_next_task_when_nothing_is_left():
    assert next_task([]) is None
    done = Task("x", Priority.HIGH, Status.DONE)
    assert next_task([done]) is None
