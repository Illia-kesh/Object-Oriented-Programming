"""Tests for task 9.5."""
import pytest

from task_9_5_transaction import Transaction


def test_commit_on_success():
    data = {"a": 1}
    with Transaction(data) as work:
        work["a"] = 2
        work["b"] = 3
    assert data == {"a": 2, "b": 3}


def test_rollback_on_error_and_error_propagates():
    data = {"a": 1}
    with pytest.raises(RuntimeError):
        with Transaction(data) as work:
            work["a"] = 99
            work["new"] = 1
            del work["a"]
            raise RuntimeError("boom")
    assert data == {"a": 1}


def test_rollback_keeps_the_same_dict_object():
    data = {"a": 1}
    with pytest.raises(ValueError):
        with Transaction(data) as work:
            work["a"] = 2
            raise ValueError
    assert data == {"a": 1}


def test_invalid_data():
    with pytest.raises(TypeError):
        Transaction([1, 2])
