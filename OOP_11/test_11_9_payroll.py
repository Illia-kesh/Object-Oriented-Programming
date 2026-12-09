"""Tests for task 11.9."""
import pytest

from task_11_9_employee import Employee
from task_11_9_payroll import Payroll
from task_11_9_salary import (
    DeveloperSalary, InternSalary, ManagerSalary, SalaryStrategy,
)
from task_11_9_services import InMemoryPayrollRepository, PayslipFormatter


def make_payroll(extra=None):
    strategies = {
        "manager": ManagerSalary(),
        "developer": DeveloperSalary(),
        "intern": InternSalary(),
    }
    strategies.update(extra or {})
    repository = InMemoryPayrollRepository()
    return Payroll(strategies, repository, PayslipFormatter()), repository


@pytest.mark.parametrize("position,expected", [
    ("manager", 1500), ("developer", 1200), ("intern", 500),
])
def test_salary_per_position(position, expected):
    payroll, repository = make_payroll()
    payroll.pay(Employee("Ann", position, 1000))
    assert repository.records == [("Ann", pytest.approx(expected))]


def test_payslip_text():
    payroll, _ = make_payroll()
    text = payroll.pay(Employee("Ann", "manager", 1000))
    assert text == "Payslip: Ann (manager)\nSalary: 1500.00"


def test_new_position_without_changing_old_code():
    class Director(SalaryStrategy):
        def calculate(self, base):
            return base * 3

    payroll, repository = make_payroll({"director": Director()})
    payroll.pay(Employee("Bob", "director", 100))
    assert repository.records == [("Bob", 300)]


def test_unknown_position_saves_nothing():
    payroll, repository = make_payroll()
    with pytest.raises(ValueError):
        payroll.pay(Employee("Eve", "wizard", 1))
    assert repository.records == []
