"""Task 11.1: the Library class from the diagram."""
from task_11_1_errors import (
    BookNotFoundError, BookUnavailableError, MemberNotRegisteredError,
)
from task_11_1_models import Book, Loan, Member


class Library:
    """Holds books and members (aggregation) and owns the loan journal
    (composition: loans live and die with the library).
    """

    def __init__(self):
        self._books = []
        self._members = []
        self._loans = []

    @property
    def loans(self):
        """The loan journal as a read-only tuple."""
        return tuple(self._loans)

    def add_book(self, book):
        """Add a Book to the shelves."""
        if not isinstance(book, Book):
            raise TypeError("expected a Book")
        self._books.append(book)

    def register(self, member):
        """Register a Member."""
        if not isinstance(member, Member):
            raise TypeError("expected a Member")
        self._members.append(member)

    def lend(self, member, title):
        """Lend a free copy of the book and record a Loan."""
        if not any(m is member for m in self._members):
            raise MemberNotRegisteredError(member.name)
        copies = [b for b in self._books if b.title == title]
        if not copies:
            raise BookNotFoundError(title)
        free = [book for book in copies if book.available]
        if not free:
            raise BookUnavailableError(title)
        free[0].check_out()
        loan = Loan(member, free[0])
        self._loans.append(loan)
        return loan

    def return_book(self, loan):
        """Close an open loan and put the book back."""
        if loan not in self._loans or loan.returned:
            raise ValueError("unknown or already returned loan")
        loan.returned = True
        loan.book.check_in()
