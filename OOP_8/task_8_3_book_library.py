"""Task 8.3: Book and Library (aggregation)."""


def require_text(value, name):
    """Raise ValueError unless `value` is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


class Book:
    """A book.

    Relationship: independent object. It is created outside and only
    referenced by libraries and readers, so it outlives both.
    """

    def __init__(self, title, author):
        require_text(title, "title")
        require_text(author, "author")
        self._title = title
        self._author = author

    @property
    def title(self):
        """Book title (read-only)."""
        return self._title

    @property
    def author(self):
        """Book author (read-only)."""
        return self._author

    def __repr__(self):
        return f"Book({self._title!r}, {self._author!r})"


class Library:
    """A collection of books.

    Relationship: aggregation. The library holds references to books
    created elsewhere; destroying the library does not destroy them.
    """

    def __init__(self, name, books=()):
        require_text(name, "name")
        self.name = name
        self._books = []
        for book in books:
            self.add_book(book)

    def add_book(self, book):
        """Add a Book; the same object cannot be added twice."""
        if not isinstance(book, Book):
            raise TypeError("expected a Book")
        if any(existing is book for existing in self._books):
            raise ValueError("this book is already in the library")
        self._books.append(book)

    def titles(self):
        """Titles of the books currently on the shelves."""
        return tuple(book.title for book in self._books)

    def has(self, title):
        """True if a book with this title is on the shelves."""
        return title in self.titles()

    def take(self, title):
        """Remove and return the first book with this title."""
        for index, book in enumerate(self._books):
            if book.title == title:
                return self._books.pop(index)
        raise LookupError(f"no book titled {title!r} in the library")

    def __len__(self):
        return len(self._books)
