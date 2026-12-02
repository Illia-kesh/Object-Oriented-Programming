"""Tests for task 8.9."""
from dataclasses import FrozenInstanceError

import pytest

from task_8_9_file import File
from task_8_9_folder import Folder


@pytest.fixture
def tree():
    root = Folder("root")
    docs = root.add_folder("docs")
    images = docs.add_folder("img")
    docs.add_file("a.txt", 10)
    images.add_file("b.png", 200)
    root.add_file("c.txt", 5)
    return root


def test_total_size_and_file_count(tree):
    assert tree.total_size() == 215
    assert tree.count_files() == 3


def test_find_returns_the_full_path(tree):
    assert tree.find("b.png") == "root/docs/img/b.png"
    assert tree.find("a.txt") == "root/docs/a.txt"
    assert tree.find("c.txt") == "root/c.txt"
    assert tree.find("img") == "root/docs/img"
    assert tree.find("root") == "root"


def test_find_missing_returns_none(tree):
    assert tree.find("missing.txt") is None


def test_empty_folders():
    root = Folder("root")
    root.add_folder("empty")
    assert root.total_size() == 0
    assert root.count_files() == 0
    assert root.find("x") is None


def test_a_subfolder_measures_only_itself(tree):
    docs = tree.children[0]
    assert docs.total_size() == 210
    assert docs.count_files() == 2


def test_children_are_read_only(tree):
    with pytest.raises(AttributeError):
        tree.children.append(File("x", 1))
    with pytest.raises(FrozenInstanceError):
        tree.children[1].size = 0


def test_duplicate_names_in_one_folder():
    root = Folder("root")
    root.add_file("a", 1)
    with pytest.raises(ValueError):
        root.add_file("a", 2)
    with pytest.raises(ValueError):
        root.add_folder("a")
    assert root.count_files() == 1


def test_same_name_in_different_folders_is_fine():
    root = Folder("root")
    root.add_file("a", 1)
    root.add_folder("sub").add_file("a", 2)
    assert root.count_files() == 2
    assert root.find("a") == "root/a"


@pytest.mark.parametrize("name", ["", "  ", "a/b", None, 5])
def test_invalid_names(name):
    with pytest.raises(ValueError):
        Folder(name)
    with pytest.raises(ValueError):
        File(name, 1)


@pytest.mark.parametrize("size", [-1, 1.5, "10", None, True])
def test_invalid_file_size(size):
    with pytest.raises(ValueError):
        File("a", size)
