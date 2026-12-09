"""Task 11.7 (I): small, focused interfaces instead of one fat one."""
from abc import ABC, abstractmethod


class Printer(ABC):
    """Can print documents."""

    @abstractmethod
    def print_document(self, document):
        """Print the document."""


class Scanner(ABC):
    """Can scan documents."""

    @abstractmethod
    def scan(self):
        """Return the scanned text."""


class FaxSender(ABC):
    """Can send faxes."""

    @abstractmethod
    def send_fax(self, document, number):
        """Fax the document to the number."""
