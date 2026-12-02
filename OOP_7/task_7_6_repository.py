"""Task 7.6: Repository interface with an in-memory implementation."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Entity identified by an integer id."""

    id: int
    name: str

    def __post_init__(self):
        valid_id = isinstance(self.id, int) and not isinstance(self.id, bool)
        if not valid_id:
            raise ValueError("id must be an integer")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string")


class Repository(ABC):
    """Storage-agnostic collection of entities that have an `id`."""

    @abstractmethod
    def add(self, entity):
        """Store a new entity; raise ValueError if its id is taken."""

    @abstractmethod
    def get(self, entity_id):
        """Return the entity; raise KeyError if it does not exist."""

    @abstractmethod
    def all(self):
        """Return all entities as a list."""

    @abstractmethod
    def remove(self, entity_id):
        """Delete the entity; raise KeyError if it does not exist."""


class InMemoryRepository(Repository):
    """Repository that keeps entities in a dict, in insertion order."""

    def __init__(self):
        self._items = {}

    def add(self, entity):
        if entity.id in self._items:
            raise ValueError(f"duplicate id: {entity.id}")
        self._items[entity.id] = entity

    def get(self, entity_id):
        return self._items[entity_id]  # a plain dict raises KeyError

    def all(self):
        return list(self._items.values())  # a copy: callers cannot break us

    def remove(self, entity_id):
        del self._items[entity_id]


def main():
    """Use the repository only through the Repository interface."""
    repo: Repository = InMemoryRepository()
    repo.add(Student(1, "Olena"))
    repo.add(Student(2, "Taras"))
    print(repo.all())
    repo.remove(1)
    print(repo.all())


if __name__ == "__main__":
    main()
