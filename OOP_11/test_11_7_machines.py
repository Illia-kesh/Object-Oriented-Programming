"""Tests for task 11.7."""
import pytest

from task_11_7_devices import MultiFunction, OldPrinter, run_print_job
from task_11_7_interfaces import FaxSender, Printer, Scanner


def test_old_printer_only_prints():
    printer = OldPrinter()
    run_print_job(printer, "doc")
    assert printer.printed == ["doc"]
    assert not isinstance(printer, Scanner)
    assert not isinstance(printer, FaxSender)
    assert not hasattr(printer, "scan")


def test_multifunction_does_everything():
    machine = MultiFunction()
    run_print_job(machine, "doc")
    machine.send_fax("memo", "123")
    assert machine.printed == ["doc"]
    assert machine.scan() == "scanned page"
    assert machine.faxes == [("123", "memo")]
    assert isinstance(machine, Printer)


def test_job_rejects_non_printers():
    with pytest.raises(TypeError):
        run_print_job("not a printer", "doc")


def test_interfaces_cannot_be_instantiated():
    for interface in (Printer, Scanner, FaxSender):
        with pytest.raises(TypeError):
            interface()
