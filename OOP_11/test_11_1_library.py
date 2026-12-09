"""Tests for task 11.1."""
import pytest

from task_11_1_errors import (
    BookNotFoundError, BookUnavailableError, LibraryError,
    MemberNotRegisteredError,
)
from task_11_1_library import Library
from task_11_1_models import Book, Member


@pytest.fixture
def setup():
    library, member = Library(), Member("Olena")
    book = Book("Dune", "Herbert")
    library.add_book(book)
    library.register(member)
    return library, member, book


def test_lend_creates_a_loan_and_hides_the_book(setup):
    library, member, book = setup
    loan = library.lend(member, "Dune")
    assert (loan.member, loan.book) == (member, book)
    assert not book.available
    assert library.loans == (loan,)


def test_return_book_makes_it_available_again(setup):
    library, member, book = setup
    loan = library.lend(member, "Dune")
    library.return_book(loan)
    assert book.available and loan.returned
    library.lend(member, "Dune")


def test_unknown_book(setup):
    library, member, _ = setup
    with pytest.raises(BookNotFoundError):
        library.lend(member, "Missing")


def test_book_already_lent(setup):
    library, member, _ = setup
    library.lend(member, "Dune")
    with pytest.raises(BookUnavailableError):
        library.lend(member, "Dune")


def test_unregistered_member(setup):
    library, _, _ = setup
    with pytest.raises(MemberNotRegisteredError):
        library.lend(Member("Stranger"), "Dune")


def test_second_copy_is_lent_when_the_first_is_out(setup):
    library, member, _ = setup
    library.add_book(Book("Dune", "Herbert"))
    first = library.lend(member, "Dune")
    second = library.lend(member, "Dune")
    assert first.book is not second.book


def test_returning_twice_or_foreign_loan(setup):
    library, member, _ = setup
    loan = library.lend(member, "Dune")
    library.return_book(loan)
    with pytest.raises(ValueError):
        library.return_book(loan)
    assert issubclass(BookNotFoundError, LibraryError)


def test_journal_is_read_only(setup):
    library, _, _ = setup
    with pytest.raises(AttributeError):
        library.loans.append(None)
