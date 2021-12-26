"""Outcome tests for the pricing catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_pricing_contract_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "pricing_contract")


def test_pricing_contract_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "pricing_contract")


def test_surcharge_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "surcharge")


def test_surcharge_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "surcharge")


def test_tariff_table_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "tariff_table")


def test_tariff_table_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "tariff_table")


def test_discount_agreement_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "discount_agreement")


def test_discount_agreement_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "discount_agreement")


def test_rebate_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "rebate")


def test_rebate_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "rebate")


def test_minimum_charge_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "minimum_charge")


def test_minimum_charge_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "minimum_charge")


def test_currency_adjustment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "currency_adjustment")


def test_currency_adjustment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "currency_adjustment")


def test_rate_review_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "rate_review")


def test_rate_review_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "rate_review")
