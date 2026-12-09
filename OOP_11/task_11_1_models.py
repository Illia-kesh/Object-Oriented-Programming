"""Task 11.1: Book, Member and Loan from the class diagram."""


def _require_text(value, name):
    """Raise ValueError unless value is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


class Book:
    """A book; the private flag says whether it is on the shelf."""

    def __init__(self, title, author):
        _require_text(title, "title")
        _require_text(author, "author")
        self.title = title
        self.author = author
        self._available = True

    @property
    def available(self):
        """True while the book is on the shelf."""
        return self._available

    def check_out(self):
        """Mark the book as lent."""
        self._available = False

    def check_in(self):
        """Mark the book as back on the shelf."""
        self._available = True


class Member:
    """A library member."""

    def __init__(self, name):
        _require_text(name, "name")
        self.name = name


class Loan:
    """A record that a member has borrowed a book."""

    def __init__(self, member, book):
        self.member = member
        self.book = book
        self.returned = False
