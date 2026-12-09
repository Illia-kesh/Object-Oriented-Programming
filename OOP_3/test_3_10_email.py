"""Tests for task 3.10."""
import pytest

from task_3_10_email import Email

BAD_ADDRESSES = [
    "", "plain", "a@@b.com", "a@b@c.com", "@b.com", "a@", "a@b",
    "a@.com", "a@b.", "a@b..com", "a b@c.com", " a@b.com", None, 5,
]


def test_parts():
    email = Email("ann@example.com")
    assert (email.user, email.domain) == ("ann", "example.com")
    assert str(email) == "ann@example.com"


@pytest.mark.parametrize("bad", BAD_ADDRESSES)
def test_invalid_addresses(bad):
    with pytest.raises(ValueError):
        Email(bad)


def test_setter_validates_and_keeps_the_old_value():
    email = Email("ann@example.com")
    with pytest.raises(ValueError):
        email.address = "broken"
    assert email.address == "ann@example.com"


def test_setter_updates_the_parts():
    email = Email("ann@example.com")
    email.address = "bob@test.org"
    assert (email.user, email.domain) == ("bob", "test.org")


def test_user_and_domain_are_read_only():
    email = Email("ann@example.com")
    with pytest.raises(AttributeError):
        email.user = "x"
    with pytest.raises(AttributeError):
        email.domain = "x.com"


def test_subdomains_are_allowed():
    assert Email("a@mail.example.co.uk").domain == "mail.example.co.uk"
