"""Task 11.9 (S): storage and formatting, each in its own class."""
from abc import ABC, abstractmethod


class PayrollRepository(ABC):
    """Stores payroll records."""

    @abstractmethod
    def save(self, name, salary):
        """Persist one record."""


class InMemoryPayrollRepository(PayrollRepository):
    """Keeps records in a list (tests and demos)."""

    def __init__(self):
        self.records = []

    def save(self, name, salary):
        self.records.append((name, salary))


class PayslipFormatter:
    """Builds the text of a payslip."""

    def format(self, employee, salary):
        """Return the payslip for an employee."""
        return (
            f"Payslip: {employee.name} ({employee.position})\n"
            f"Salary: {salary:.2f}"
        )
