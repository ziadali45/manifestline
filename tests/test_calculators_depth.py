"""Depth calculator outcomes and registry reachability."""

import inspect

import pytest

from manifestline import calculators, calculators_freight
from manifestline.errors import DomainError


def test_revenue_tonne_and_loads() -> None:
    assert calculators_freight.revenue_tonne_grams(500_000, 2_000_000_000) == 2_000_000
    assert calculators_freight.revenue_tonne_grams(3_000_000, 1_000_000_000) == 3_000_000
    assert calculators_freight.stack_weight_grams(24_000_000, 4) == 96_000_000
    assert calculators_freight.axle_load_grams(40_000_000, 6) == 6_666_667
    with pytest.raises(DomainError):
        calculators_freight.axle_load_grams(100, 0)


def test_pricing_calculators() -> None:
    assert calculators_freight.insurance_value_cents(1_000_000, 1000) == 1_100_000
    assert calculators_freight.freight_all_kinds_cents(100_000, 1000, 500) == 104_500
    assert calculators_freight.break_even_units(100_000, 5_000, 3_000) == 50
    assert calculators_freight.break_even_units(100_000, 3_000, 3_000) is None


def test_transit_and_emissions() -> None:
    assert calculators_freight.transit_days(12_000, 800) == 15
    assert calculators_freight.transit_days(12_001, 800) == 16
    assert calculators_freight.co2_grams(10_000, 15, 20) == 3_000_000
    with pytest.raises(DomainError):
        calculators_freight.co2_grams(-1, 15, 20)
    assert calculators_freight.load_factor_bp(20_000, 25_000) == 8000
    assert calculators_freight.load_factor_bp(20_000, 0) is None


def test_depth_calculators_wired() -> None:
    for name in calculators_freight.REGISTRY:
        assert name in calculators.REGISTRY
    assert (
        calculators.run("co2-grams", {"distance_km": 100, "grams_per_tonne_km": 15, "tonnes": 2})
        == 3000
    )
    helpers = {
        obj
        for name, obj in vars(calculators_freight).items()
        if inspect.isfunction(obj)
        and not name.startswith("_")
        and obj.__module__ == calculators_freight.__name__
    }
    wired = {item.func for item in calculators_freight.REGISTRY.values()}
    assert helpers <= wired
