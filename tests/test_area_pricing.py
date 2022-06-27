"""Outcome tests for the pricing catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_pricing_contract_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pricing_contract",
        {"reference": "PRICING_CONTRACT-D1", "starts_on": "2027-04-01", "ends_on": "2027-04-01"},
        invalid="expired",
        valid="active",
        duplicate=True,
    )


def test_surcharge_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "surcharge",
        {
            "code": "SURCHARGE-D1",
            "label": "surcharge label",
            "amount_cents": 127400,
            "valid_from": "2027-04-02",
            "valid_until": "2027-04-02",
        },
        invalid="expired",
        valid="active",
        duplicate=True,
    )


def test_tariff_table_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_table",
        {
            "code": "TARIFF_TABLE-D1",
            "origin": "tariff_table origin",
            "destination": "tariff_table destination",
            "published_on": "2027-04-03",
        },
        invalid="superseded",
        valid="published",
        duplicate=True,
    )


def test_discount_agreement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "discount_agreement",
        {"discount_bp": 248, "starts_on": "2027-04-04", "ends_on": "2027-04-04"},
        invalid="expired",
        valid="active",
    )


def test_rebate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rebate",
        {"amount_cents": 168500, "period_label": "rebate period_label"},
        invalid="paid",
        valid="approved",
    )


def test_minimum_charge_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "minimum_charge",
        {"kind": "freight", "amount_cents": 182200},
        invalid="active",
        valid="retired",
    )


def test_currency_adjustment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "currency_adjustment",
        {
            "currency": "currency_adjustment currency",
            "adjustment_bp": 359,
            "effective_on": "2027-04-07",
        },
        invalid="expired",
        valid="active",
    )


def test_rate_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rate_review",
        {
            "period_label": "rate_review period_label",
            "held_on": "2027-04-08",
            "chair": "rate_review chair",
        },
        invalid="actions_open",
        valid="held",
    )
