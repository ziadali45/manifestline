"""Outcome tests for the sustainability catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "emission_record",
        "corrected>verified",
        {"co2_grams": 4613, "method": "default", "recorded_on": "2027-04-01"},
    ),
    (
        "carbon_report",
        "superseded>published",
        {
            "period_label": "carbon_report period_label",
            "total_co2_grams": 5226,
            "published_on": "2027-04-02",
        },
    ),
    (
        "fuel_record",
        "corrected>verified",
        {"fuel_type": "vlsfo", "quantity_grams": 5839, "recorded_on": "2027-04-03"},
    ),
    (
        "offset_purchase",
        "cancelled>retired",
        {
            "reference": "OFFSET_PURCHASE-D1",
            "co2_grams": 6452,
            "cost_cents": 154800,
            "purchased_on": "2027-04-04",
            "registry": "offset_purchase registry",
        },
    ),
    (
        "efficiency_measure",
        "measured>adopted",
        {
            "title": "efficiency_measure title",
            "saving_bp": 285,
            "owner": "efficiency_measure owner",
            "adopted_on": "2027-04-05",
        },
    ),
    (
        "green_corridor",
        "closed>active",
        {
            "code": "GREEN_CORRIDOR-D1",
            "origin": "green_corridor origin",
            "destination": "green_corridor destination",
        },
    ),
    (
        "sustainability_certificate",
        "expired>granted",
        {
            "reference": "SUSTAINABILITY_CERTIFICATE-D1",
            "scheme": "sustainability_certificate scheme",
            "issued_on": "2027-04-07",
            "expires_on": "2027-04-07",
        },
    ),
    (
        "modal_shift",
        "implemented>approved",
        {"from_mode": "sea", "to_mode": "sea", "saving_bp": 396},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_sustainability_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
