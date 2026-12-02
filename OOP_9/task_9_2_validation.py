"""Task 9.2: validation errors that carry the field name."""
import re

MIN_AGE, MAX_AGE = 0, 150
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class ValidationError(Exception):
    """A single field failed validation."""

    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message


def _check_name(user):
    name = user.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("name", "must be a non-empty string")


def _check_age(user):
    age = user.get("age")
    is_int = isinstance(age, int) and not isinstance(age, bool)
    if not is_int or not MIN_AGE <= age <= MAX_AGE:
        raise ValidationError("age", f"must be {MIN_AGE}..{MAX_AGE}")


def _check_email(user):
    email = user.get("email")
    if not isinstance(email, str) or not EMAIL_PATTERN.match(email):
        raise ValidationError("email", "must look like a@b.c")


CHECKS = (_check_name, _check_age, _check_email)


def validate_user(user):
    """Raise ValidationError for the first invalid field."""
    if not isinstance(user, dict):
        raise ValidationError("user", "must be a dict")
    for check in CHECKS:
        check(user)


def collect_errors(user):
    """Return ALL validation errors as a list (empty if valid)."""
    if not isinstance(user, dict):
        return [ValidationError("user", "must be a dict")]
    errors = []
    for check in CHECKS:
        try:
            check(user)
        except ValidationError as error:
            errors.append(error)
    return errors
