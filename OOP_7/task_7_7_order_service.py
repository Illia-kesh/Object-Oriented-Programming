"""Task 7.7: OrderService depends only on the Logger interface."""
import sys
from contextlib import suppress

from task_7_7_loggers import (
    ERROR, INFO, ListLogger, Logger, NullLogger, StreamLogger,
)


def _require_valid_order(item, quantity):
    """Raise ValueError unless the order has an item and a positive count."""
    if not isinstance(item, str) or not item.strip():
        raise ValueError("item must be a non-empty string")
    is_count = isinstance(quantity, int) and not isinstance(quantity, bool)
    if not is_count or quantity <= 0:
        raise ValueError("quantity must be a positive integer")


class OrderService:
    """Places orders and logs both successful and failed ones."""

    def __init__(self, logger):
        if not isinstance(logger, Logger):
            raise TypeError("logger must be a Logger")
        self._logger = logger

    def place_order(self, item, quantity):
        """Log the result; a rejected order is logged and then re-raised."""
        try:
            _require_valid_order(item, quantity)
        except ValueError as error:
            self._logger.log(ERROR, f"Order rejected: {error}")
            raise
        message = f"Order placed: {quantity} x {item}"
        self._logger.log(INFO, message)
        return message


def main():
    """Run the same service with three different loggers."""
    memory = ListLogger()
    for logger in (memory, StreamLogger(sys.stdout), NullLogger()):
        service = OrderService(logger)
        service.place_order("book", 2)
        with suppress(ValueError):  # the failure is already logged
            service.place_order("", 1)
    print(memory.entries)


if __name__ == "__main__":
    main()
