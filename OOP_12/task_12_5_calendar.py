"""Task 12.5: Calendar."""
from validators import require_in_range, require_positive_int

MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
FEBRUARY = 2
LEAP_DIVISOR, CENTURY, LEAP_CENTURY = 4, 100, 400


class Calendar:
    """High Cohesion: answers questions about dates."""

    @staticmethod
    def is_leap_year(year):
        """Gregorian leap-year rule."""
        require_positive_int(year, "year")
        if year % LEAP_CENTURY == 0:
            return True
        return year % LEAP_DIVISOR == 0 and year % CENTURY != 0

    @staticmethod
    def days_in_month(year, month):
        """Number of days in the month (1..12) of the year."""
        require_positive_int(month, "month")
        require_in_range(month, "month", (1, len(MONTH_DAYS)))
        if month == FEBRUARY and Calendar.is_leap_year(year):
            return MONTH_DAYS[month - 1] + 1
        return MONTH_DAYS[month - 1]
