"""Task 11.4 (S): formatting only. New formats = new classes (O)."""
from abc import ABC, abstractmethod


class Formatter(ABC):
    """Turns report data into text."""

    @abstractmethod
    def format(self, data):
        """Return the text representation of `data`."""


class TextFormatter(Formatter):
    """Human-readable text."""

    def format(self, data):
        return f"Sum: {data.total()}\nAverage: {data.average():.2f}"


class CsvFormatter(Formatter):
    """Two-line CSV with a header."""

    def format(self, data):
        return f"sum,average\n{data.total()},{data.average():.2f}"
