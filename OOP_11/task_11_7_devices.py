"""Task 11.7 (I): devices implement only what they can really do."""
from task_11_7_interfaces import FaxSender, Printer, Scanner


class OldPrinter(Printer):
    """Prints and nothing else; it is not forced to fake scan/fax."""

    def __init__(self):
        self.printed = []

    def print_document(self, document):
        self.printed.append(document)


class MultiFunction(Printer, Scanner, FaxSender):
    """Does everything."""

    def __init__(self):
        self.printed = []
        self.faxes = []

    def print_document(self, document):
        self.printed.append(document)

    def scan(self):
        return "scanned page"

    def send_fax(self, document, number):
        self.faxes.append((number, document))


def run_print_job(printer, document):
    """Needs only a Printer, so ANY printer works."""
    if not isinstance(printer, Printer):
        raise TypeError("expected a Printer")
    printer.print_document(document)
