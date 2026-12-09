"""Task 11.10 (O, L): validation rules; each returns an error or None."""
from abc import ABC, abstractmethod

MIN_PASSWORD_LENGTH = 8


class Validator(ABC):
    """One validation rule. Every rule is substitutable."""

    @abstractmethod
    def check(self, user):
        """Return an error message, or None if the user is fine."""


class NameRule(Validator):
    """The name must not be blank."""

    def check(self, user):
        if not user.name.strip():
            return "name must not be empty"
        return None


class EmailRule(Validator):
    """The e-mail must contain '@' and a dot after it."""

    def check(self, user):
        local, _, domain = user.email.partition("@")
        if not local or "." not in domain:
            return "email is not valid"
        return None


class PasswordRule(Validator):
    """The password must be long enough."""

    def __init__(self, min_length=MIN_PASSWORD_LENGTH):
        self._min_length = min_length

    def check(self, user):
        if len(user.password) < self._min_length:
            return f"password needs {self._min_length}+ characters"
        return None
