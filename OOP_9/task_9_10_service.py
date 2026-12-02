"""Task 9.10: a service that translates and aggregates errors."""
from task_9_10_errors import BatchError, UserNotFoundError

USERS = {1: "Ann", 2: "Bob"}


def find_user(user_id, users=USERS):
    """Return a user's name or raise UserNotFoundError."""
    try:
        return users[user_id]
    except KeyError as error:
        raise UserNotFoundError(user_id) from error


def process_all(user_ids, users=USERS):
    """Look up every id; raise one BatchError listing all failures."""
    names, failures = [], {}
    for user_id in user_ids:
        try:
            names.append(find_user(user_id, users))
        except UserNotFoundError as error:
            failures[user_id] = error
    if failures:
        raise BatchError(failures)
    return names
