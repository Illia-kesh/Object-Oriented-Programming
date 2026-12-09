"""Task 11.9 (O): one strategy per position; add more, never edit."""
from abc import ABC, abstractmethod

MANAGER_FACTOR = 1.5
DEVELOPER_FACTOR = 1.2
INTERN_FACTOR = 0.5


class SalaryStrategy(ABC):
    """Computes the salary for a base amount."""

    @abstractmethod
    def calculate(self, base):
        """Return the salary."""


class FactorStrategy(SalaryStrategy):
    """Salary = base multiplied by a fixed factor."""

    def __init__(self, factor):
        self._factor = factor

    def calculate(self, base):
        return base * self._factor


class ManagerSalary(FactorStrategy):
    """Managers earn 1.5 x base."""

    def __init__(self):
        super().__init__(MANAGER_FACTOR)


class DeveloperSalary(FactorStrategy):
    """Developers earn 1.2 x base."""

    def __init__(self):
        super().__init__(DEVELOPER_FACTOR)


class InternSalary(FactorStrategy):
    """Interns earn 0.5 x base."""

    def __init__(self):
        super().__init__(INTERN_FACTOR)
