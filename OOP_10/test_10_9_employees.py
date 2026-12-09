"""Tests for task 10.9."""
import pytest

from task_10_9_employees import (
    Employee, dept_totals, group_by, sort_employees, top_n,
)

STAFF = [
    Employee("Ann", "dev", 3000),
    Employee("Bob", "qa", 2000),
    Employee("Cid", "dev", 4000),
    Employee("Dan", "qa", 2500),
]


def names(employees):
    return [employee.name for employee in employees]


def test_sort_by_dept_then_salary_descending():
    assert names(sort_employees(STAFF)) == ["Cid", "Ann", "Dan", "Bob"]


def test_group_by():
    groups = group_by(STAFF, lambda e: e.dept)
    assert names(groups["dev"]) == ["Ann", "Cid"]
    assert set(groups) == {"dev", "qa"}


def test_top_n():
    assert names(top_n(STAFF, 2)) == ["Cid", "Ann"]
    assert top_n(STAFF, 0) == []
    assert len(top_n(STAFF, 99)) == 4


def test_dept_totals():
    assert dept_totals(STAFF) == {"dev": 7000, "qa": 4500}


def test_empty_input():
    assert sort_employees([]) == []
    assert group_by([], lambda e: e.dept) == {}
    assert dept_totals([]) == {}


def test_invalid_n():
    with pytest.raises(ValueError):
        top_n(STAFF, -1)
