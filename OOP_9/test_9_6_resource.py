"""Tests for task 9.6."""
import pytest

from task_9_6_resource import opened


def test_closed_after_normal_use():
    with opened("db") as resource:
        resource.use()
        assert resource.is_open
    assert not resource.is_open
    assert resource.log == ["used"]


def test_closed_even_after_an_error():
    with pytest.raises(ValueError):
        with opened("db") as resource:
            raise ValueError("boom")
    assert not resource.is_open


def test_using_a_closed_resource_fails():
    with opened("db") as resource:
        pass
    with pytest.raises(RuntimeError):
        resource.use()


def test_double_close_is_safe():
    with opened("db") as resource:
        resource.close()
    assert not resource.is_open
