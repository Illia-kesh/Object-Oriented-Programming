"""Task 8.9: File, the leaf of the file-system tree."""
from dataclasses import dataclass


def check_name(name):
    """Raise ValueError unless `name` is a non-empty string without '/'."""
    if not isinstance(name, str) or not name.strip() or "/" in name:
        raise ValueError("name must be a non-empty string without '/'")


@dataclass(frozen=True)
class File:
    """A file with a size in bytes. Immutable.

    Relationship: part of a Folder (composition); created by the folder.
    """

    name: str
    size: int

    def __post_init__(self):
        check_name(self.name)
        valid = isinstance(self.size, int) and not isinstance(self.size, bool)
        if not valid or self.size < 0:
            raise ValueError("size must be a non-negative integer")

    def total_size(self):
        """A file's total size is its own size."""
        return self.size

    def count_files(self):
        """A file counts as one file."""
        return 1

    def find_path(self, name, parent_path):
        """Path of this file if the name matches, otherwise None."""
        path = f"{parent_path}/{self.name}" if parent_path else self.name
        return path if self.name == name else None
