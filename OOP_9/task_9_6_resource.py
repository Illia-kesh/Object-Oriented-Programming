"""Task 9.6: a resource that is always released."""
from contextlib import contextmanager


class Resource:
    """A resource that must be closed after use."""

    def __init__(self, name):
        self.name = name
        self.is_open = True
        self.log = []

    def use(self):
        """Do some work; fails if the resource is closed."""
        if not self.is_open:
            raise RuntimeError(f"{self.name} is closed")
        self.log.append("used")

    def close(self):
        """Release the resource; safe to call twice."""
        self.is_open = False


@contextmanager
def opened(name):
    """Open a Resource and guarantee it is closed afterwards."""
    resource = Resource(name)
    try:
        yield resource
    finally:
        resource.close()
