"""Task 7.2: Template Method with SalesReport and InventoryReport."""
from abc import ABC, abstractmethod

DECIMALS = 2
DEFAULT_FOOTER = "-- end of report --"


class Report(ABC):
    """Template method: build() fixes the layout, subclasses fill steps."""

    def build(self):
        """Skeleton of the algorithm; subclasses must not override it."""
        lines = [self.header(), *self.body(), self.footer()]
        return "\n".join(lines)

    @abstractmethod
    def header(self):
        """Return the title line."""

    @abstractmethod
    def body(self):
        """Return the content as a list of lines."""

    def footer(self):
        """Hook with a default value; subclasses may override it."""
        return DEFAULT_FOOTER


def _checked_numbers(data):
    """Copy a name -> number mapping, rejecting bad values early."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dict")
    for name, value in data.items():
        is_number = isinstance(value, (int, float))
        if isinstance(value, bool) or not is_number or value < 0:
            raise ValueError(f"invalid value for {name!r}: {value!r}")
    return dict(data)


class SalesReport(Report):
    """Sales per product; the footer shows the grand total."""

    def __init__(self, sales):
        self._sales = _checked_numbers(sales)

    def header(self):
        return "Sales report"

    def body(self):
        return [
            f"{product}: {amount:.{DECIMALS}f}"
            for product, amount in self._sales.items()
        ]

    def footer(self):
        total = sum(self._sales.values())
        return f"Total: {total:.{DECIMALS}f}"


class InventoryReport(Report):
    """Stock per item; keeps the default footer."""

    def __init__(self, stock):
        self._stock = _checked_numbers(stock)

    def header(self):
        return "Inventory report"

    def body(self):
        return [f"{item}: {qty} pcs" for item, qty in self._stock.items()]


def main():
    """Same build() call, different report content."""
    reports = (
        SalesReport({"apple": 10, "pear": 5.5}),
        InventoryReport({"apple": 40, "pear": 12}),
    )
    for report in reports:
        print(report.build())
        print()


if __name__ == "__main__":
    main()
