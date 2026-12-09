"""Task 12.7: InvoiceRepository."""
from task_12_7_invoice import Invoice


class InvoiceRepository:
    """GRASP Pure Fabrication.

    It is not a real-world concept: we invented it so that Invoice
    stays cohesive and storage concerns live in one place.
    """

    def __init__(self):
        self._invoices = {}

    def save(self, invoice):
        """Store an invoice; the same number replaces the old record."""
        if not isinstance(invoice, Invoice):
            raise ValueError("expected an Invoice")
        self._invoices[invoice.number] = invoice

    def find(self, number):
        """The invoice with this number, or None."""
        return self._invoices.get(number)

    def total_amount(self):
        """Sum of all stored amounts."""
        return sum(i.amount for i in self._invoices.values())
