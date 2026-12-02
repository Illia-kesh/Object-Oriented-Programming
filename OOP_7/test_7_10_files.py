"""Tests for task 7.10."""
import pytest

from task_7_10_files import (
    MemoryFile, ReadOnlyFile, Readable, Writable, copy,
)


def test_interfaces_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Readable()
    with pytest.raises(TypeError):
        Writable()


def test_memory_file_implements_both_interfaces():
    file = MemoryFile("a")
    file.write("b")
    assert file.read() == "ab"
    assert isinstance(file, Readable) and isinstance(file, Writable)


def test_read_only_file_implements_one_interface():
    file = ReadOnlyFile("fixed")
    assert file.read() == "fixed"
    assert isinstance(file, Readable)
    assert not isinstance(file, Writable)


def test_copy_between_implementations():
    target = MemoryFile()
    copy(ReadOnlyFile("hello"), target)
    assert target.read() == "hello"
    copy(target, target)  # reading and writing the same object is fine
    assert target.read() == "hellohello"


def test_copy_of_empty_content():
    target = MemoryFile("keep")
    copy(ReadOnlyFile(""), target)
    assert target.read() == "keep"


def test_copy_to_read_only_file_is_rejected():
    source = MemoryFile("data")
    with pytest.raises(TypeError):
        copy(source, ReadOnlyFile("x"))
    assert source.read() == "data"


@pytest.mark.parametrize("bad_source", ["text", None, 5])
def test_copy_from_non_readable_is_rejected(bad_source):
    target = MemoryFile()
    with pytest.raises(TypeError):
        copy(bad_source, target)
    assert target.read() == ""


def test_files_hold_text_only():
    with pytest.raises(TypeError):
        MemoryFile(5)
    with pytest.raises(TypeError):
        MemoryFile().write(None)
    with pytest.raises(TypeError):
        ReadOnlyFile(b"bytes")
