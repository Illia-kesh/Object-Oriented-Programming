"""Tests for task 12.4."""
from task_12_4_customer import Customer
from task_12_4_geo import Address, City
from task_12_4_shipping import Shipping


def customer_in(city):
    return Customer("Ann", Address("Main st", City(city)))


def test_known_and_unknown_cities():
    shipping = Shipping()
    assert shipping.cost(customer_in("Kyiv")) == 50
    assert shipping.cost(customer_in("Lviv")) == 80
    assert shipping.cost(customer_in("Uman")) == 100


def test_customer_delegates_the_city_name():
    assert customer_in("Kyiv").city_name() == "Kyiv"


def test_works_with_any_object_that_has_city_name():
    class FakeCustomer:
        def city_name(self):
            return "Lviv"

    assert Shipping().cost(FakeCustomer()) == 80


def test_customer_does_not_leak_address_or_city():
    customer = customer_in("Kyiv")
    assert not hasattr(customer, "address")
    assert not hasattr(customer, "city")
