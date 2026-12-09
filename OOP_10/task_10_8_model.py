"""Task 10.8: enums and the Task dataclass."""
from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Life cycle of a task."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Task priority; IntEnum so priorities compare as numbers."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    """A task with a priority and a status."""

    title: str
    priority: Priority
    status: Status = Status.TODO

    def advance(self):
        """Move to the next status; a finished task cannot advance."""
        order = list(Status)
        position = order.index(self.status)
        if position == len(order) - 1:
            raise ValueError("the task is already done")
        self.status = order[position + 1]
