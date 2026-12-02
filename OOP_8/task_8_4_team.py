"""Task 8.4: Employee and Team (many-to-many aggregation)."""
import math


def _require_text(value, name):
    """Raise ValueError unless `value` is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


class Employee:
    """An employee who can belong to several teams.

    Relationship: aggregation (many-to-many). The employee exists
    independently; Team keeps both sides of the link in sync.
    """

    def __init__(self, name, salary):
        _require_text(name, "name")
        valid = (
            isinstance(salary, (int, float))
            and not isinstance(salary, bool)
            and math.isfinite(salary)
            and salary >= 0
        )
        if not valid:
            raise ValueError("salary must be a non-negative number")
        self.name = name
        self.salary = salary
        self._teams = []

    @property
    def teams(self):
        """The teams this employee belongs to (a read-only snapshot)."""
        return tuple(self._teams)

    def _attach(self, team):
        """Called by Team only, to record the other side of the link."""
        self._teams.append(team)

    def _detach(self, team):
        """Called by Team only, to drop the other side of the link."""
        self._teams.remove(team)


class Team:
    """A team of employees.

    Relationship: aggregation (many-to-many). The team references its
    members without owning them; both sides are updated together.
    """

    def __init__(self, name):
        _require_text(name, "name")
        self.name = name
        self._members = []

    @property
    def members(self):
        """The members (a read-only snapshot)."""
        return tuple(self._members)

    def add_member(self, employee):
        """Add an employee (idempotent) and register the team with them."""
        if not isinstance(employee, Employee):
            raise TypeError("expected an Employee")
        if employee in self._members:
            return
        self._members.append(employee)
        employee._attach(self)

    def remove_member(self, employee):
        """Remove an employee from the team and the team from them."""
        if employee not in self._members:
            raise ValueError("this employee is not a member of the team")
        self._members.remove(employee)
        employee._detach(self)

    def total_salary(self):
        """Sum of the members' salaries."""
        return sum(member.salary for member in self._members)


def main():
    """One employee in two teams."""
    ann, bob = Employee("Ann", 3000), Employee("Bob", 2500)
    dev, qa = Team("Dev"), Team("QA")
    dev.add_member(ann)
    dev.add_member(bob)
    qa.add_member(ann)
    print(dev.total_salary(), qa.total_salary())
    print([team.name for team in ann.teams])


if __name__ == "__main__":
    main()
