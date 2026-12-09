"""Tests for task 12.9."""
import pytest

from task_12_9_cached import CachedRates
from task_12_9_money import Money
from task_12_9_rates import FixedRates, RateProvider

RATES = {("USD", "UAH"): 40, ("UAH", "USD"): 0.025}


def test_convert_with_fixed_rates():
    assert Money(10, "USD").convert("UAH", FixedRates(RATES)) == \
        Money(400, "UAH")


def test_same_client_code_works_with_the_cached_provider():
    cached = CachedRates(FixedRates(RATES))
    assert Money(10, "USD").convert("UAH", cached) == Money(400, "UAH")


def test_cache_counts_source_calls():
    cached = CachedRates(FixedRates(RATES))
    for _ in range(3):
        Money(1, "USD").convert("UAH", cached)
    assert cached.source_calls == 1
    Money(1, "UAH").convert("USD", cached)
    assert cached.source_calls == 2


def test_same_currency_and_missing_rate():
    provider = FixedRates(RATES)
    assert Money(5, "USD").convert("USD", provider) == Money(5, "USD")
    with pytest.raises(ValueError):
        Money(5, "EUR").convert("UAH", provider)


def test_both_providers_share_the_interface():
    assert isinstance(FixedRates({}), RateProvider)
    assert isinstance(CachedRates(FixedRates({})), RateProvider)
    with pytest.raises(TypeError):
        RateProvider()


def test_invalid_input():
    with pytest.raises(ValueError):
        Money(1, "USD").convert("UAH", "not a provider")
    with pytest.raises(ValueError):
        FixedRates({("A", "B"): 0})
    with pytest.raises(ValueError):
        CachedRates("nope")
