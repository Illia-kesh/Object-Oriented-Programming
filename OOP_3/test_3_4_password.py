"""Tests for task 3.4."""
import pytest

from task_3_4_password import Password


def test_check_accepts_only_the_right_password():
    password = Password("secret123")
    assert password.check("secret123")
    assert not password.check("secret124")
    assert not password.check("")


def test_set_replaces_the_password():
    password = Password("secret123")
    password.set("another456")
    assert password.check("another456")
    assert not password.check("secret123")


@pytest.mark.parametrize("bad", ["short", "1234567", "", None, 12345678])
def test_too_short_or_invalid(bad):
    with pytest.raises(ValueError):
        Password(bad)


def test_failed_set_keeps_the_old_password():
    password = Password("secret123")
    with pytest.raises(ValueError):
        password.set("tiny")
    assert password.check("secret123")


def test_the_password_cannot_be_read_back():
    password = Password("secret123")
    assert not hasattr(password, "password")
    stored = repr(vars(password))
    assert "secret123" not in stored


def test_same_password_gets_different_hashes():
    first, second = Password("secret123"), Password("secret123")
    assert vars(first)["_hash"] != vars(second)["_hash"]


def test_non_string_candidate_is_rejected():
    assert not Password("secret123").check(None)
