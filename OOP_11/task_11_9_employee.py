"""Task 11.9 (S): the employee is plain data, nothing else."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Employee:
    """Name, position and base salary."""

    name: str
    position: str
    base: float
