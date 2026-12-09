"""Task 11.4 (S): the report data and its statistics, nothing else."""


class ReportData:
    """Numbers plus their statistics."""

    def __init__(self, values):
        self._values = list(values)

    def total(self):
        """Sum of the values."""
        return sum(self._values)

    def average(self):
        """Mean value; ValueError for empty data."""
        if not self._values:
            raise ValueError("no data to average")
        return self.total() / len(self._values)
