"""Tests for task 8.3."""
import gc
import weakref

import pytest

from task_8_3_book_library import Book, Library
from task_8_3_reader import Reader


@pytest.fixture
def world():
    dune, emma = Book("Dune", "Herbert"), Book("Emma", "Austen")
    return dune, emma, Library("City", [dune, emma]), Reader("Olena")


def test_borrow_moves_the_book_to_the_reader(world):
    dune, _, library, reader = world
    assert reader.borrow(library, "Dune") is dune
    assert reader.books == (dune,)
    assert library.titles() == ("Emma",)
    assert not library.has("Dune")


def test_give_back_returns_the_book(world):
    _, _, library, reader = world
    reader.borrow(library, "Dune")
    reader.give_back(library, "Dune")
    assert reader.books == ()
    assert library.has("Dune")
    assert len(library) == 2


def test_books_survive_library_destruction():
    # Built locally: a fixture would keep its own reference alive.
    dune = Book("Dune", "Herbert")
    library, reader = Library("City", [dune]), Reader("Olena")
    reader.borrow(library, "Dune")
    library_ref = weakref.ref(library)
    del library
    gc.collect()
    assert library_ref() is None
    assert dune.title == "Dune"
    assert reader.books == (dune,)


def test_borrowing_something_unavailable(world):
    dune, _, library, reader = world
    with pytest.raises(LookupError):
        reader.borrow(library, "Missing")
    reader.borrow(library, "Dune")
    with pytest.raises(LookupError):
        reader.borrow(library, "Dune")
    assert reader.books == (dune,)


def test_giving_back_something_not_borrowed(world):
    _, _, library, reader = world
    with pytest.raises(LookupError):
        reader.give_back(library, "Dune")
    assert len(library) == 2


def test_reader_books_is_a_snapshot(world):
    dune, _, library, reader = world
    reader.borrow(library, "Dune")
    snapshot = reader.books
    reader.give_back(library, "Dune")
    assert snapshot == (dune,)


def test_invalid_input():
    library = Library("City")
    with pytest.raises(LookupError):
        library.take("anything")
    with pytest.raises(TypeError):
        library.add_book("not a book")
    book = Book("A", "B")
    library.add_book(book)
    with pytest.raises(ValueError):
        library.add_book(book)
    with pytest.raises(ValueError):
        Book("", "B")
    with pytest.raises(ValueError):
        Reader("")
