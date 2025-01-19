"""Outcome tests for the cross_border_parcels catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_cross_border_parcels import REGISTRY

BEHAVIOUR_CASES = (
    (
        "cross_border_parcel",
        "delivered>exported",
        {
            "reference": "CBP-100",
            "origin_country": "EG",
            "destination_country": "DE",
            "service": "express",
            "weight_grams": 2400,
            "postage_cents": 6850,
            "posted_on": "2027-04-01",
        },
    ),
    (
        "parcel_customs_declaration",
        "cleared>submitted",
        {
            "code": "PCD-7",
            "contents": "cotton garments",
            "hs_code": "6109.10",
            "declared_value_cents": 42000,
            "duty_bp": 1200,
            "declared_on": "2027-04-03",
        },
    ),
    (
        "parcel_duty_payment",
        "paid>requested",
        {"reference": "PDP-3", "payer": "recipient", "amount_cents": 5040, "paid_on": "2027-04-06"},
    ),
    (
        "parcel_hub_sort",
        "dispatched>sorted",
        {
            "code": "PHS-19",
            "hub_name": "Cairo gateway hub",
            "sort_lane": "DE-FRA-04",
            "handling_cents": 340,
            "sorted_on": "2027-04-02",
            "scanned": True,
        },
    ),
    (
        "parcel_last_mile_attempt",
        "delivered>out_for_delivery",
        {
            "code": "PLM-52",
            "attempt_count": 1,
            "courier_name": "D. Khalil",
            "outcome": "pending",
            "fee_cents": 890,
            "attempted_on": "2027-04-08",
        },
    ),
    (
        "parcel_return_shipment",
        "received>authorised",
        {
            "reference": "PRS-11",
            "reason": "undeliverable",
            "weight_grams": 2350,
            "return_freight_cents": 5925,
            "returned_on": "2027-04-20",
        },
    ),
    (
        "parcel_locker_drop",
        "collected>deposited",
        {
            "code": "PLD-28",
            "locker_bank": "Nasr City locker bank 4",
            "compartment_size": "medium",
            "fee_cents": 450,
            "expires_on": "2027-04-12",
            "pin_issued": True,
        },
    ),
    (
        "parcel_linehaul_manifest",
        "departed>loaded",
        {
            "code": "PLH-5",
            "origin_hub": "Cairo gateway",
            "destination_hub": "Frankfurt gateway",
            "parcel_count": 3840,
            "total_grams": 9216000,
            "linehaul_cents": 1840000,
            "departs_on": "2027-04-02",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cross_border_parcels_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cross_border_parcels_reports_exact(engine: Engine, seed) -> None:
    parcel = seed(
        "cross_border_parcel",
        reference="CBP-R1",
        origin_country="EG",
        destination_country="DE",
        service="express",
        weight_grams=2400,
        postage_cents=6850,
    )
    returned = seed(
        "cross_border_parcel",
        reference="CBP-R2",
        origin_country="EG",
        destination_country="FR",
        service="standard",
        weight_grams=1800,
        postage_cents=3200,
    )
    for state in ("exported", "in_transit", "out_for_delivery", "returned"):
        engine.transition(ACTOR, "cross_border_parcel", returned["id"], state)
    declaration = seed(
        "parcel_customs_declaration",
        cross_border_parcel=parcel["id"],
        code="PCD-R1",
        contents="cotton garments",
        declared_value_cents=42000,
    )
    seed(
        "parcel_duty_payment",
        parcel_customs_declaration=declaration["id"],
        reference="PDP-R1",
        payer="recipient",
        amount_cents=5040,
    )
    parcel_return = seed(
        "parcel_return_shipment",
        cross_border_parcel=parcel["id"],
        reference="PRS-R1",
        reason="refused",
        weight_grams=2350,
        return_freight_cents=5925,
    )
    for state in ("authorised", "in_transit", "received", "restocked"):
        engine.transition(ACTOR, "parcel_return_shipment", parcel_return["id"], state)
    assert REGISTRY["cross-border-parcel-pipeline"](engine, ACTOR) == {
        "parcels_by_state": {"accepted": 1, "returned": 1},
        "declarations_by_state": {"drafted": 1},
        "returns_by_state": {"restocked": 1},
    }
    assert REGISTRY["parcel-postage-by-service"](engine, ACTOR) == {
        "postage_cents_by_service": {"express": 6850},
        "postage": 10050,
        "postage_known": 2,
    }
    assert REGISTRY["parcel-duty-and-returns"](engine, ACTOR) == {
        "restocked_return_totals": {"return_freight_cents": 5925, "weight_grams": 2350},
        "duty_cents_by_state": {"assessed": 5040},
    }
