"""Задача 5.6 — Person, Student, Teacher."""
import pytest


def _check_text(value, what):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} має бути непорожнім рядком")


class Person:
    """Особа: прізвище та вік."""

    def __init__(self, last_name, age):
        _check_text(last_name, "прізвище")
        if not isinstance(age, int) or isinstance(age, bool) or not 0 <= age <= 150:
            raise ValueError("вік має бути цілим числом від 0 до 150")
        self.last_name = last_name
        self.age = age

    def info(self):
        return f"{self.last_name}, {self.age} р."


class Student(Person):
    """Студент: особа з навчальною групою."""

    def __init__(self, last_name, age, group):
        super().__init__(last_name, age)
        _check_text(group, "група")
        self.group = group

    def info(self):
        return super().info() + f", група {self.group}"


class Teacher(Person):
    """Викладач: особа з кафедрою."""

    def __init__(self, last_name, age, department):
        super().__init__(last_name, age)
        _check_text(department, "кафедра")
        self.department = department

    def info(self):
        return super().info() + f", кафедра {self.department}"


def students_only(people):
    """Повертає зі списку людей лише студентів (через isinstance)."""
    return [p for p in people if isinstance(p, Student)]


# ---------------------------- тести ----------------------------

def test_info_extends_base():
    assert Person("Шевченко", 30).info() == "Шевченко, 30 р."
    assert Student("Коваль", 19, "КН-21").info() == "Коваль, 19 р., група КН-21"
    assert Teacher("Бойко", 45, "Інформатики").info() == "Бойко, 45 р., кафедра Інформатики"


def test_students_only():
    s1, s2 = Student("А", 18, "G1"), Student("Б", 20, "G2")
    people = [Person("В", 40), s1, Teacher("Г", 50, "K"), s2]
    assert students_only(people) == [s1, s2]
    assert students_only([]) == []
    assert students_only([Teacher("Г", 50, "K")]) == []


def test_isinstance():
    s, t = Student("А", 18, "G1"), Teacher("Б", 40, "K")
    assert isinstance(s, Student) and isinstance(s, Person)
    assert not isinstance(s, Teacher)
    assert not isinstance(t, Student)
    assert (s.last_name, s.age, s.group) == ("А", 18, "G1")


@pytest.mark.parametrize("args", [("", 20), ("А", -1), ("А", 151), ("А", "20"), ("А", 20.5), (None, 20)])
def test_invalid_person(args):
    with pytest.raises(ValueError):
        Person(*args)


def test_boundary_ages():
    assert Person("А", 0).age == 0
    assert Person("А", 150).age == 150


def test_invalid_group_and_department():
    with pytest.raises(ValueError):
        Student("А", 20, "")
    with pytest.raises(ValueError):
        Teacher("А", 40, None)
    with pytest.raises(ValueError):
        Student("", 20, "G1")  # помилка від конструктора предка
