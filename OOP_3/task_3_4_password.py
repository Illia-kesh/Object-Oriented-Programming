"""Task 3.4: Password that stores only a salted hash."""
import hashlib
import hmac
import os

MIN_LENGTH = 8
SALT_BYTES = 16
ITERATIONS = 100_000


def _digest(password, salt):
    """Slow salted hash (PBKDF2-HMAC-SHA256)."""
    data = password.encode("utf-8")
    return hashlib.pbkdf2_hmac("sha256", data, salt, ITERATIONS)


class Password:
    """Keeps a hash and a random salt, never the password itself."""

    def __init__(self, initial):
        self.set(initial)

    def set(self, new):
        """Replace the password (at least 8 characters)."""
        if not isinstance(new, str) or len(new) < MIN_LENGTH:
            raise ValueError(f"password needs {MIN_LENGTH}+ characters")
        self._salt = os.urandom(SALT_BYTES)
        self._hash = _digest(new, self._salt)

    def check(self, candidate):
        """True if the candidate matches (constant-time comparison)."""
        if not isinstance(candidate, str):
            return False
        return hmac.compare_digest(
            self._hash, _digest(candidate, self._salt))


def main():
    """Check right and wrong passwords."""
    password = Password("secret123")
    print(password.check("secret123"), password.check("wrong"))


if __name__ == "__main__":
    main()
