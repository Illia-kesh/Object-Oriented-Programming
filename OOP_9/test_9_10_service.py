"""Tests for task 9.10."""
import pytest

from task_9_10_errors import BatchError, NotFoundError, UserNotFoundError
from task_9_10_service import find_user, process_all


def test_find_user():
    assert find_user(1) == "Ann"


def test_missing_user_is_translated_and_chained():
    with pytest.raises(UserNotFoundError) as info:
        find_user(99)
    assert info.value.user_id == 99
    assert isinstance(info.value.__cause__, KeyError)
    assert isinstance(info.value, NotFoundError)


def test_process_all_success():
    assert process_all([1, 2]) == ["Ann", "Bob"]
    assert process_all([]) == []


def test_batch_reports_every_failure():
    with pytest.raises(BatchError) as info:
        process_all([1, 7, 2, 8])
    assert set(info.value.failures) == {7, 8}
    assert all(isinstance(e, UserNotFoundError)
               for e in info.value.failures.values())
