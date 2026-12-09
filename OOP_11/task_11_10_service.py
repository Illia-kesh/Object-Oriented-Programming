"""Task 11.10: the service; rules are data, dependencies injected."""
from task_11_10_user import RegistrationError


class RegistrationService:
    """Validates, stores and welcomes a new user."""

    def __init__(self, validators, repository, notifier):
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user):
        """Register the user or raise RegistrationError."""
        errors = [
            error for error in
            (rule.check(user) for rule in self._validators) if error
        ]
        if self._repository.exists(user.email):
            errors.append("email is already registered")
        if errors:
            raise RegistrationError(errors)
        self._repository.save(user)
        self._notifier.send(user.email, f"Welcome, {user.name}!")
