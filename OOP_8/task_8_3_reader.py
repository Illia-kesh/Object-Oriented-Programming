"""Task 8.3: a Reader borrows books from a Library (aggregation)."""
import gc
import weakref

from task_8_3_book_library import Book, Library, require_text


class Reader:
    """A reader who borrows books.

    Relationship: aggregation. The reader references borrowed books but
    does not own them.
    """

    def __init__(self, name):
        require_text(name, "name")
        self.name = name
        self._books = []

    @property
    def books(self):
        """Snapshot of the borrowed books."""
        return tuple(self._books)

    def borrow(self, library, title):
        """Move a book from the library to this reader."""
        book = library.take(title)
        self._books.append(book)
        return book

    def give_back(self, library, title):
        """Move a borrowed book back to the library."""
        for index, book in enumerate(self._books):
            if book.title == title:
                library.add_book(book)
                del self._books[index]
                return
        raise LookupError(f"{self.name} has not borrowed {title!r}")


def main():
    """Show that books outlive a destroyed library."""
    book = Book("Dune", "Frank Herbert")
    library = Library("City library", [book])
    reader = Reader("Olena")
    reader.borrow(library, "Dune")
    library_ref = weakref.ref(library)
    del library
    gc.collect()
    print("library alive:", library_ref() is not None)
    print("reader still has:", reader.books)


if __name__ == "__main__":
    main()
