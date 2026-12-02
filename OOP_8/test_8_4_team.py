"""Tests for task 8.4."""
import pytest

from task_8_4_team import Employee, Team


@pytest.fixture
def people():
    ann, bob = Employee("Ann", 3000), Employee("Bob", 2500)
    return ann, bob, Team("Dev"), Team("QA")


def test_add_member_updates_both_sides(people):
    ann, bob, dev, _ = people
    dev.add_member(ann)
    assert dev.members == (ann,)
    assert ann.teams == (dev,)
    assert bob.teams == ()


def test_employee_can_be_in_several_teams(people):
    ann, _, dev, qa = people
    dev.add_member(ann)
    qa.add_member(ann)
    assert ann.teams == (dev, qa)
    assert dev.members == (ann,)
    assert qa.members == (ann,)


def test_remove_member_updates_both_sides(people):
    ann, _, dev, qa = people
    dev.add_member(ann)
    qa.add_member(ann)
    dev.remove_member(ann)
    assert dev.members == ()
    assert ann.teams == (qa,)


def test_total_salary(people):
    ann, bob, dev, qa = people
    assert dev.total_salary() == 0
    dev.add_member(ann)
    dev.add_member(bob)
    qa.add_member(bob)
    assert dev.total_salary() == 5500
    assert qa.total_salary() == 2500


def test_adding_twice_is_idempotent(people):
    ann, _, dev, _ = people
    dev.add_member(ann)
    dev.add_member(ann)
    assert dev.members == (ann,)
    assert ann.teams == (dev,)
    assert dev.total_salary() == 3000


def test_removing_a_non_member(people):
    ann, _, dev, _ = people
    with pytest.raises(ValueError):
        dev.remove_member(ann)


def test_links_cannot_be_edited_from_outside(people):
    ann, _, dev, _ = people
    dev.add_member(ann)
    with pytest.raises(AttributeError):
        dev.members.append(ann)
    with pytest.raises(AttributeError):
        ann.teams.append(dev)


def test_invalid_input(people):
    _, _, dev, _ = people
    with pytest.raises(TypeError):
        dev.add_member("Ann")
    with pytest.raises(ValueError):
        Employee("", 100)
    with pytest.raises(ValueError):
        Employee("X", -1)
    with pytest.raises(ValueError):
        Team("")
