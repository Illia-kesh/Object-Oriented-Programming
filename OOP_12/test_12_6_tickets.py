"""Tests for task 12.6."""
import pytest

from task_12_6_group import Group
from task_12_6_tickets import Adult, Child, Senior
from task_12_6_total import total


def test_each_type_has_its_price():
    assert Adult().price(100) == 100
    assert Child().price(100) == 50
    assert Senior().price(100) == 70


def test_total_of_mixed_tickets():
    assert total([Adult(), Child(), Senior()], 100) == 220
    assert total([], 100) == 0


def test_group_is_added_without_changing_total():
    assert Group(4).price(100) == pytest.approx(360)
    assert total([Adult(), Group(2)], 100) == pytest.approx(280)


def test_invalid_input():
    with pytest.raises(ValueError):
        total([Adult()], -1)
    with pytest.raises(ValueError):
        total(["adult"], 100)
    with pytest.raises(ValueError):
        Group(0)
