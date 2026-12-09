"""Task 10.8: queries over lists of tasks."""
from task_10_8_model import Status


def by_status(tasks, status):
    """All tasks that have the given status."""
    return [task for task in tasks if task.status is status]


def next_task(tasks):
    """Unfinished task with the highest priority, or None."""
    unfinished = [task for task in tasks if task.status is not Status.DONE]
    return max(unfinished, key=lambda task: task.priority, default=None)
