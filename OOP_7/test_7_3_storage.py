"""Tests for task 7.3."""
import pytest

from task_7_3_counting_storage import CountingStorage
from task_7_3_storage import MemoryStorage, Storage, backup


def make_storage(**items):
    storage = MemoryStorage()
    for key, value in items.items():
        storage.save(key, value)
    return storage


def test_interface_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Storage()


def test_incomplete_implementation_stays_abstract():
    class SaveOnly(Storage):
        def save(self, key, value):
            pass

    with pytest.raises(TypeError):
        SaveOnly()


def test_memory_storage_roundtrip():
    storage = make_storage(a=1, b=2)
    assert storage.load("a") == 1
    assert storage.keys() == ("a", "b")
    storage.save("a", 10)  # saving again overwrites
    assert storage.load("a") == 10
    storage.delete("a")
    assert storage.keys() == ("b",)


def test_missing_key_raises_key_error():
    storage = MemoryStorage()
    with pytest.raises(KeyError):
        storage.load("nope")
    with pytest.raises(KeyError):
        storage.delete("nope")


def test_counting_storage_counts_operations():
    counting = CountingStorage(make_storage(b=2))
    counting.save("a", 1)
    counting.load("a")
    counting.keys()
    counting.delete("b")
    assert counting.count("save") == 1
    assert counting.count("load") == 1
    assert counting.count("keys") == 1
    assert counting.count("delete") == 1
    assert counting.total_operations == 4


def test_counting_storage_delegates_and_counts_failures():
    inner = MemoryStorage()
    counting = CountingStorage(inner)
    counting.save("a", 1)
    assert inner.load("a") == 1
    with pytest.raises(KeyError):
        counting.load("missing")
    assert counting.count("load") == 1


def test_backup_copies_everything_and_overwrites():
    src = make_storage(a=1, b=2)
    dst = make_storage(a=99)
    assert backup(src, dst) == 2
    assert dst.load("a") == 1
    assert dst.keys() == ("a", "b")


def test_backup_of_empty_source():
    assert backup(MemoryStorage(), MemoryStorage()) == 0


def test_backup_works_through_wrappers():
    src = CountingStorage(make_storage(a=1))
    dst = CountingStorage(MemoryStorage())
    backup(src, dst)
    assert src.count("load") == 1
    assert dst.count("save") == 1


def test_invalid_arguments():
    with pytest.raises(TypeError):
        CountingStorage({})
    with pytest.raises(TypeError):
        backup({}, MemoryStorage())
