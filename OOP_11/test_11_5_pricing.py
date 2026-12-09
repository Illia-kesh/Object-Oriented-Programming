"""Tests for task 11.5."""
import pytest

from task_11_5_employee import EmployeeDiscount
from task_11_5_pricing import default_pricer


@pytest.mark.parametrize("kind,expected", [
    ("regular", 100), ("vip", 80), ("student", 90),
])
def test_old_behaviour_is_preserved(kind, expected):
    assert default_pricer().price(kind, 100) == pytest.approx(expected)


def test_employee_discount_is_added_without_changes():
    pricer = default_pricer()
    pricer.register("employee", EmployeeDiscount())
    assert pricer.price("employee", 100) == pytest.approx(70)
    assert pricer.price("vip", 100) == pytest.approx(80)


def test_unknown_kind_and_negative_amount():
    pricer = default_pricer()
    with pytest.raises(ValueError):
        pricer.price("alien", 10)
    with pytest.raises(ValueError):
        pricer.price("vip", -1)


def test_zero_amount():
    assert default_pricer().price("vip", 0) == 0


def test_register_requires_a_discount():
    with pytest.raises(TypeError):
        default_pricer().register("x", "not a discount")
