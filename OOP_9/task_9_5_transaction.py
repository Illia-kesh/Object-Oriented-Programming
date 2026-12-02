"""Task 9.5: a transaction that rolls back when an error happens."""


class Transaction:
    """Context manager that restores a dict if the block fails."""

    def __init__(self, data):
        if not isinstance(data, dict):
            raise TypeError("data must be a dict")
        self._data = data
        self._snapshot = None

    def __enter__(self):
        self._snapshot = dict(self._data)
        return self._data

    def __exit__(self, exc_type, exc, traceback):
        if exc_type is not None:
            self._data.clear()
            self._data.update(self._snapshot)
        return False  # never swallow the error
