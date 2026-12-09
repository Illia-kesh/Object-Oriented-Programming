"""Task 3.10: Email with a validating setter."""


def _split(address):
    """Return (user, domain) or raise ValueError for a bad address."""
    if not isinstance(address, str) or address != address.strip():
        raise ValueError("address must be a string without outer spaces")
    if address.count("@") != 1 or any(c.isspace() for c in address):
        raise ValueError("address needs exactly one '@' and no spaces")
    user, domain = address.split("@")
    labels = domain.split(".")
    if not user or "." not in domain or not all(labels):
        raise ValueError("address needs a user and a domain like a.bc")
    return user, domain


class Email:
    """An e-mail address; user and domain are read-only parts."""

    def __init__(self, address):
        self.address = address

    @property
    def address(self):
        """The full address; assigning validates it."""
        return f"{self._user}@{self._domain}"

    @address.setter
    def address(self, value):
        self._user, self._domain = _split(value)

    @property
    def user(self):
        """Part before '@' (read-only)."""
        return self._user

    @property
    def domain(self):
        """Part after '@' (read-only)."""
        return self._domain

    def __str__(self):
        return self.address


def main():
    """Parse an address."""
    email = Email("ann@example.com")
    print(email.user, email.domain)


if __name__ == "__main__":
    main()
