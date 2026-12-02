"""Task 7.3: Storage interface, MemoryStorage and backup()."""
from abc import ABC, abstractmethod


class Storage(ABC):
    """Key-value storage interface."""

    @abstractmethod
    def save(self, key, value):
        """Store a value under a key, overwriting an existing one."""

    @abstractmethod
    def load(self, key):
        """Return the stored value; raise KeyError if the key is missing."""

    @abstractmethod
    def delete(self, key):
        """Remove a key; raise KeyError if the key is missing."""

    @abstractmethod
    def keys(self):
        """Return all keys as a tuple."""


class MemoryStorage(Storage):
    """Storage that keeps everything in a dict."""

    def __init__(self):
        self._data = {}

    def save(self, key, value):
        self._data[key] = value

    def load(self, key):
        return self._data[key]  # a plain dict already raises KeyError

    def delete(self, key):
        del self._data[key]

    def keys(self):
        return tuple(self._data)


def backup(src, dst):
    """Copy every key from src to dst and return how many were copied."""
    if not isinstance(src, Storage) or not isinstance(dst, Storage):
        raise TypeError("src and dst must be Storage objects")
    keys = src.keys()
    for key in keys:
        dst.save(key, src.load(key))
    return len(keys)
