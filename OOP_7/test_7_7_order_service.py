"""Tests for task 7.7."""
import io

import pytest

from task_7_7_loggers import (
    ERROR, INFO, ListLogger, Logger, NullLogger, StreamLogger,
)
from task_7_7_order_service import OrderService


def test_interface_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Logger()


def test_list_logger_records_entries():
    logger = ListLogger()
    logger.log(INFO, "hello")
    assert logger.entries == ((INFO, "hello"),)


def test_stream_logger_writes_formatted_lines():
    stream = io.StringIO()
    StreamLogger(stream).log(ERROR, "boom")
    assert stream.getvalue() == "[ERROR] boom\n"


def test_null_logger_accepts_anything():
    assert NullLogger().log(INFO, "ignored") is None


def test_successful_order_is_logged():
    logger = ListLogger()
    message = OrderService(logger).place_order("book", 2)
    assert message == "Order placed: 2 x book"
    assert logger.entries == ((INFO, message),)


def test_failed_order_is_logged_and_raised():
    logger = ListLogger()
    with pytest.raises(ValueError):
        OrderService(logger).place_order("book", 0)
    level, text = logger.entries[0]
    assert level == ERROR
    assert "quantity" in text


def test_service_works_with_every_logger():
    stream = io.StringIO()
    for logger in (ListLogger(), StreamLogger(stream), NullLogger()):
        assert OrderService(logger).place_order("pen", 1)
    assert "[INFO]" in stream.getvalue()


@pytest.mark.parametrize("item, quantity", [("", 1), ("  ", 1), (None, 1),
                                            ("a", -1), ("a", 1.5),
                                            ("a", True), ("a", "2")])
def test_invalid_orders(item, quantity):
    logger = ListLogger()
    with pytest.raises(ValueError):
        OrderService(logger).place_order(item, quantity)
    assert logger.entries[0][0] == ERROR


def test_service_requires_a_logger():
    with pytest.raises(TypeError):
        OrderService("not a logger")
