"""Task 12.6: total() with no `if` on the ticket type."""
from task_12_6_tickets import Ticket
from validators import require_number


def total(tickets, base):
    """Sum of the prices of all tickets (polymorphic call)."""
    require_number(base, "base")
    if base < 0:
        raise ValueError("base must not be negative")
    tickets = list(tickets)
    if not all(isinstance(ticket, Ticket) for ticket in tickets):
        raise ValueError("every item must be a Ticket")
    return sum(ticket.price(base) for ticket in tickets)
