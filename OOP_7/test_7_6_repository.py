"""Tests for task 7.6."""
import pytest

from task_7_6_repository import InMemoryRepository, Repository, Student


@pytest.fixture
def repo():
    repository = InMemoryRepository()
    repository.add(Student(1, "Olena"))
    repository.add(Student(2, "Taras"))
    return repository


def test_interface_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Repository()


def test_incomplete_implementation_stays_abstract():
    class AddOnly(Repository):
        def add(self, entity):
            pass

    with pytest.raises(TypeError):
        AddOnly()


def test_add_get_and_all(repo):
    assert repo.get(1) == Student(1, "Olena")
    assert repo.all() == [Student(1, "Olena"), Student(2, "Taras")]


def test_duplicate_id_raises_value_error(repo):
    with pytest.raises(ValueError):
        repo.add(Student(1, "Another"))
    assert len(repo.all()) == 2


def test_get_and_remove_missing_raise_key_error(repo):
    with pytest.raises(KeyError):
        repo.get(99)
    with pytest.raises(KeyError):
        repo.remove(99)


def test_remove(repo):
    repo.remove(1)
    assert repo.all() == [Student(2, "Taras")]
    with pytest.raises(KeyError):
        repo.get(1)


def test_all_returns_a_copy(repo):
    repo.all().clear()
    assert len(repo.all()) == 2


def test_empty_repository():
    assert InMemoryRepository().all() == []


@pytest.mark.parametrize("args", [("1", "A"), (None, "A"), (True, "A"),
                                  (1, ""), (1, None)])
def test_invalid_student(args):
    with pytest.raises(ValueError):
        Student(*args)
