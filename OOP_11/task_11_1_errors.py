"""Task 11.1: library errors."""


class LibraryError(Exception):
    """Base class for library errors."""


class BookNotFoundError(LibraryError):
    """No book with this title exists in the library."""


class BookUnavailableError(LibraryError):
    """Every copy of the book is already lent out."""


class MemberNotRegisteredError(LibraryError):
    """The member is not registered in this library."""
