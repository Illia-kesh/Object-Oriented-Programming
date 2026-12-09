"""Tests for task 12.7."""
import pytest

from task_12_7_invoice import Invoice
from task_12_7_repository import InvoiceRepository


def test_save_and_find():
    repository = InvoiceRepository()
    invoice = Invoice("A-1", 100)
    repository.save(invoice)
    assert repository.find("A-1") is invoice
    assert repository.find("missing") is None


def test_same_number_replaces_the_record():
    repository = InvoiceRepository()
    repository.save(Invoice("A-1", 100))
    repository.save(Invoice("A-1", 250))
    assert repository.find("A-1").amount == 250
    assert repository.total_amount() == 250


def test_total_amount():
    repository = InvoiceRepository()
    assert repository.total_amount() == 0
    repository.save(Invoice("A-1", 100))
    repository.save(Invoice("A-2", 50.5))
    assert repository.total_amount() == 150.5


def test_invoice_cannot_save_itself():
    invoice = Invoice("A-1", 1)
    assert not hasattr(invoice, "save")
    with pytest.raises(AttributeError):
        invoice.amount = 5


@pytest.mark.parametrize("number,amount", [("", 1), ("A", -1), ("A", "1")])
def test_invalid_invoice(number, amount):
    with pytest.raises(ValueError):
        Invoice(number, amount)
