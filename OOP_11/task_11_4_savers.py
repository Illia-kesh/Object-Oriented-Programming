"""Task 11.4 (S): saving only; the service depends on the interface."""
from abc import ABC, abstractmethod


class Saver(ABC):
    """Stores finished report text somewhere."""

    @abstractmethod
    def save(self, text):
        """Persist the text."""


class FileSaver(Saver):
    """Writes the text to a file."""

    def __init__(self, path):
        self._path = path

    def save(self, text):
        with open(self._path, "w", encoding="utf-8") as file:
            file.write(text)


class MemorySaver(Saver):
    """Test double that keeps the text in memory."""

    def __init__(self):
        self.saved = []

    def save(self, text):
        self.saved.append(text)
