"""Task 9.10: layered errors for a small user service."""


class NotFoundError(Exception):
    """Low-level: something does not exist."""


class UserNotFoundError(NotFoundError):
    """Domain-level: a user does not exist."""

    def __init__(self, user_id):
        super().__init__(f"user {user_id} not found")
        self.user_id = user_id


class BatchError(Exception):
    """Some items of a batch failed; `failures` maps id -> error."""

    def __init__(self, failures):
        super().__init__(f"{len(failures)} item(s) failed")
        self.failures = failures
