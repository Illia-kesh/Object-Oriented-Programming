"""Task 10.9: sorting, grouping and aggregating employees."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Employee:
    """An employee record."""

    name: str
    dept: str
    salary: float


def sort_employees(items):
    """Sort by department, then by salary from highest to lowest."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items, key):
    """Group items into a dict: key(item) -> list of items."""
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def top_n(items, n):
    """The n best-paid employees."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    return sorted(items, key=lambda e: -e.salary)[:n]


def dept_totals(items):
    """Total salary per department."""
    totals = defaultdict(float)
    for employee in items:
        totals[employee.dept] += employee.salary
    return dict(totals)
