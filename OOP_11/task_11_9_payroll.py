"""Task 11.9: Payroll orchestrates strategies, storage and format."""


class Payroll:
    """Pays employees using injected collaborators."""

    def __init__(self, strategies, repository, formatter):
        self._strategies = dict(strategies)
        self._repository = repository
        self._formatter = formatter

    def pay(self, employee):
        """Compute, store and format one employee's salary."""
        strategy = self._strategies.get(employee.position)
        if strategy is None:
            raise ValueError(f"unknown position: {employee.position!r}")
        salary = strategy.calculate(employee.base)
        self._repository.save(employee.name, salary)
        return self._formatter.format(employee, salary)
