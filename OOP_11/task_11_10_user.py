"""Task 11.10: the user value object and the service's error."""
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """A person who wants to register."""

    name: str
    email: str
    password: str


class RegistrationError(Exception):
    """Registration failed; `errors` lists every reason."""

    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = list(errors)
