"""Outcome tests for the valuables catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_valuables import REGISTRY

BEHAVIOUR_CASES = (
    (
        "valuable_shipment",
        "delivered>sealed",
        {
            "reference": "VS-100",
            "origin_vault": "Cairo vault 1",
            "destination_vault": "Zurich vault 4",
            "commodity": "bullion",
            "parcel_count": 6,
            "freight_cents": 950000,
            "dispatch_on": "2027-05-04",
        },
    ),
    (
        "valuable_parcel",
        "in_transit>sealed",
        {
            "code": "VP-41",
            "contents": "gold bars",
            "weight_grams": 12500,
            "declared_value_cents": 25000000,
            "seal_number": "SL-8841",
        },
    ),
    (
        "vault_deposit_record",
        "stored>received",
        {
            "code": "VD-7",
            "vault_name": "Zurich vault 4",
            "shelf_code": "B-17",
            "deposit_value_cents": 25000000,
            "received_on": "2027-05-06",
        },
    ),
    (
        "armored_vehicle_run",
        "en_route>loaded",
        {
            "code": "VR-5",
            "vehicle_plate": "ZH-4417",
            "crew_size": 3,
            "route_name": "airport to vault",
            "run_cost_cents": 320000,
            "run_on": "2027-05-06",
        },
    ),
    (
        "valuable_escort_assignment",
        "escorting>briefed",
        {
            "code": "VE-2",
            "escort_name": "R. Keller",
            "fee_cents": 280000,
            "travel_cost_cents": 92000,
            "starts_on": "2027-05-04",
        },
    ),
    (
        "bullion_bar_record",
        "sealed>assayed",
        {
            "code": "BB-1001",
            "metal": "gold",
            "fineness_bp": 9999,
            "weight_grams": 12500,
            "value_cents": 25000000,
            "assayed_on": "2027-05-01",
        },
    ),
    (
        "valuable_seal_check",
        "intact>checking",
        {
            "code": "VK-9",
            "checker": "T. Frei",
            "seal_number": "SL-8841",
            "fee_cents": 35000,
            "checked_on": "2027-05-06",
        },
    ),
    (
        "valuable_insurance_cover",
        "active>bound",
        {
            "code": "VC-6",
            "insured_value_cents": 25000000,
            "premium_bp": 95,
            "premium_cents": 237500,
            "starts_on": "2027-05-04",
            "ends_on": "2027-06-04",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_valuables_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_valuables_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "valuable_shipment",
        reference="VS-R1",
        origin_vault="Cairo vault 1",
        destination_vault="Zurich vault 4",
        commodity="bullion",
        parcel_count=6,
        freight_cents=950000,
    )
    cancelled = seed(
        "valuable_shipment",
        reference="VS-R2",
        origin_vault="Cairo vault 1",
        destination_vault="Dubai vault 2",
        commodity="currency",
        parcel_count=3,
        freight_cents=400000,
    )
    engine.transition(ACTOR, "valuable_shipment", cancelled["id"], "cancelled")
    parcel = seed(
        "valuable_parcel",
        valuable_shipment=shipment["id"],
        code="VP-R1",
        contents="gold bars",
        weight_grams=12500,
        declared_value_cents=25000000,
    )
    for state in ("sealed", "in_transit", "delivered"):
        engine.transition(ACTOR, "valuable_parcel", parcel["id"], state)
    seed(
        "valuable_seal_check",
        valuable_parcel=parcel["id"],
        code="VK-R1",
        checker="T. Frei",
        seal_number="SL-8841",
    )
    seed(
        "vault_deposit_record",
        valuable_shipment=shipment["id"],
        code="VD-R1",
        vault_name="Zurich vault 4",
        deposit_value_cents=25000000,
    )
    assert REGISTRY["valuables-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "parcels_by_state": {"delivered": 1},
        "seal_checks_by_state": {"scheduled": 1},
    }
    assert REGISTRY["valuables-freight-by-commodity"](engine, ACTOR) == {
        "freight_cents_by_commodity": {"bullion": 950000},
        "freight": 1350000,
        "freight_known": 2,
    }
    assert REGISTRY["valuables-parcel-and-vault"](engine, ACTOR) == {
        "delivered_parcel_totals": {"declared_value_cents": 25000000, "weight_grams": 12500},
        "deposit_value_cents_by_state": {"expected": 25000000},
    }
