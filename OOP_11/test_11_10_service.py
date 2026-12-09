"""Tests for task 11.10 (all collaborators are fakes)."""
import pytest

from task_11_10_ports import FakeNotifier, InMemoryUserRepository
from task_11_10_rules import EmailRule, NameRule, PasswordRule, Validator
from task_11_10_service import RegistrationService
from task_11_10_user import RegistrationError, User

GOOD = User("Ann", "ann@example.com", "secret123")


def make_service(extra_rules=()):
    rules = [NameRule(), EmailRule(), PasswordRule(), *extra_rules]
    repository, notifier = InMemoryUserRepository(), FakeNotifier()
    return RegistrationService(rules, repository, notifier), repository, \
        notifier


def test_successful_registration():
    service, repository, notifier = make_service()
    service.register(GOOD)
    assert repository.users == {"ann@example.com": GOOD}
    assert notifier.sent == [("ann@example.com", "Welcome, Ann!")]


def test_all_errors_are_reported_together():
    service, repository, notifier = make_service()
    with pytest.raises(RegistrationError) as info:
        service.register(User(" ", "bad", "123"))
    assert len(info.value.errors) == 3
    assert repository.users == {} and notifier.sent == []


def test_duplicate_email_is_rejected():
    service, _, notifier = make_service()
    service.register(GOOD)
    with pytest.raises(RegistrationError):
        service.register(GOOD)
    assert len(notifier.sent) == 1


def test_new_rule_added_without_changing_the_service():
    class NoSpacesInName(Validator):
        def check(self, user):
            return "no spaces" if " " in user.name else None

    service, _, _ = make_service([NoSpacesInName()])
    with pytest.raises(RegistrationError):
        service.register(User("Ann Lee", "a@b.co", "secret123"))


def test_no_rules_accepts_anyone_with_a_new_email():
    service = RegistrationService(
        [], InMemoryUserRepository(), FakeNotifier())
    service.register(User("", "", ""))
