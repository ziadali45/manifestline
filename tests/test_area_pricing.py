"""Outcome tests for the pricing catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "pricing_contract",
        "expired>active",
        {"reference": "PRICING_CONTRACT-D1", "starts_on": "2027-04-01", "ends_on": "2027-04-01"},
    ),
    (
        "surcharge",
        "expired>active",
        {
            "code": "SURCHARGE-D1",
            "label": "surcharge label",
            "amount_cents": 127400,
            "valid_from": "2027-04-02",
            "valid_until": "2027-04-02",
        },
    ),
    (
        "tariff_table",
        "superseded>published",
        {
            "code": "TARIFF_TABLE-D1",
            "origin": "tariff_table origin",
            "destination": "tariff_table destination",
            "published_on": "2027-04-03",
        },
    ),
    (
        "discount_agreement",
        "expired>active",
        {"discount_bp": 248, "starts_on": "2027-04-04", "ends_on": "2027-04-04"},
    ),
    ("rebate", "paid>approved", {"amount_cents": 168500, "period_label": "rebate period_label"}),
    ("minimum_charge", "active>retired", {"kind": "freight", "amount_cents": 182200}),
    (
        "currency_adjustment",
        "expired>active",
        {
            "currency": "currency_adjustment currency",
            "adjustment_bp": 359,
            "effective_on": "2027-04-07",
        },
    ),
    (
        "rate_review",
        "actions_open>held",
        {
            "period_label": "rate_review period_label",
            "held_on": "2027-04-08",
            "chair": "rate_review chair",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_pricing_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
