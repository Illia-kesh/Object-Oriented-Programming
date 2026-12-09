"""Task 11.5 (O): a NEW discount added without editing old files."""
from task_11_5_discounts import RateDiscount

EMPLOYEE_RATE = 0.30


class EmployeeDiscount(RateDiscount):
    """Employees get 30% off."""

    def __init__(self):
        super().__init__(EMPLOYEE_RATE)
