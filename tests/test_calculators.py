"""Freight arithmetic outcomes and registry wiring."""

import inspect

import pytest

from manifestline import calculators
from manifestline.errors import DomainError


def test_volumetric_and_chargeable() -> None:
    assert calculators.volumetric_grams(1200, 1000, 800, 6000) == 160_000
    assert calculators.chargeable_grams(100_000, 160_000) == 160_000
    assert calculators.chargeable_grams(200_000, 160_000) == 200_000
    with pytest.raises(DomainError):
        calculators.volumetric_grams(0, 1000, 800, 6000)


def test_money_calculators() -> None:
    assert calculators.duty_cents(1_000_000, 500) == 50_000
    assert calculators.vat_cents(1_050_000, 2000) == 210_000
    assert calculators.landed_cost_cents(100, 50, 30, 20) == 200
    assert calculators.insurance_premium_cents(1_000_000, 30, 2_500) == 3_000
    assert calculators.insurance_premium_cents(100_000, 30, 2_500) == 2_500
    assert calculators.markup_cents(100_000, 1500) == 115_000
    assert calculators.discount_cents(100_000, 1000) == 90_000
    assert calculators.convert_cents(100_000, 9200) == 92_000
    with pytest.raises(DomainError):
        calculators.discount_cents(100, 10001)


def test_time_based_charges() -> None:
    assert calculators.demurrage_cents(10, 5_000, 7) == 15_000
    assert calculators.demurrage_cents(5, 5_000, 7) == 0
    assert calculators.detention_cents(3, 4_000) == 12_000
    assert calculators.late_fee_cents(365_000, 30, 1000) == 3_000
    assert calculators.late_fee_cents(365_000, 0, 1000) == 0


def test_ratios_and_splits() -> None:
    assert calculators.margin_bp(200_000, 150_000) == 2500
    assert calculators.margin_bp(0, 150_000) is None
    assert calculators.teu_utilisation_bp(33_000, 66_000) == 5000
    assert calculators.pallet_positions(10_000_000, 1_200_000) == 8
    assert calculators.stowage_factor_mm3_per_gram(2_000_000, 1000) == 2000
    assert calculators.stowage_factor_mm3_per_gram(2_000_000, 0) is None
    parts = calculators.split_cents(100, 3)
    assert parts == [34, 33, 33]
    assert sum(parts) == 100
    assert calculators.cbm_mm3(1000, 1000, 1000, 2) == 2_000_000_000


def test_registry_run_and_errors() -> None:
    assert calculators.run("duty", {"customs_value_cents": 1000, "duty_bp": 500}) == 50
    with pytest.raises(DomainError):
        calculators.run("nope", {})
    with pytest.raises(DomainError) as caught:
        calculators.run("duty", {"customs_value_cents": 1000})
    assert caught.value.code == "missing_field"
    with pytest.raises(DomainError) as caught:
        calculators.run("duty", {"customs_value_cents": 1, "duty_bp": 1, "x": 1})
    assert caught.value.code == "unknown_field"


def test_every_math_helper_is_wired() -> None:
    wired = {item.func for item in calculators.REGISTRY.values()}
    helpers = {
        obj
        for name, obj in vars(calculators).items()
        if inspect.isfunction(obj)
        and not name.startswith("_")
        and obj.__module__ == calculators.__name__
        and name not in {"run"}
    }
    assert helpers <= wired, f"unwired helpers: {helpers - wired}"
