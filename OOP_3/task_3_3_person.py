"""Task 3.3: Person with validated name and age."""
from validators import require_in_range, require_int, require_text

MIN_AGE, MAX_AGE = 0, 150
ADULT_AGE = 18


class Person:
    """A person; name and age are validated properties."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        """Name without surrounding spaces (never empty)."""
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "name")

    @property
    def age(self):
        """Age in whole years, from 0 to 150."""
        return self._age

    @age.setter
    def age(self, value):
        require_int(value, "age")
        self._age = require_in_range(value, "age", (MIN_AGE, MAX_AGE))

    @property
    def is_adult(self):
        """True from 18 years old (read-only)."""
        return self._age >= ADULT_AGE


def main():
    """Create a person and check adulthood."""
    person = Person("  Ann ", 17)
    print(person.name, person.is_adult)
    person.age = 18
    print(person.is_adult)


if __name__ == "__main__":
    main()
