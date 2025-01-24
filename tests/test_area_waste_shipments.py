"""Outcome tests for the waste_shipments catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_waste_shipments import REGISTRY

BEHAVIOUR_CASES = (
    (
        "waste_shipment",
        "delivered>collected",
        {
            "reference": "WST-300",
            "waste_stream": "mixed packaging waste",
            "waste_category": "industrial",
            "load_grams": 18500000,
            "freight_cents": 380000,
            "collected_on": "2027-07-01",
            "delivered_on": "2027-07-04",
        },
    ),
    (
        "waste_transfer_note",
        "signed>issued",
        {
            "code": "WTN-14",
            "producer_name": "Delta Plastics",
            "carrier_name": "Nile Haulage",
            "note_grams": 18500000,
            "fee_cents": 15000,
            "issued_on": "2027-07-01",
        },
    ),
    (
        "hazardous_waste_consignment",
        "accepted>declared",
        {
            "code": "HWC-5",
            "hazard_property": "ecotoxic",
            "package_count": 36,
            "disposal_cents": 720000,
            "manifested_on": "2027-07-02",
        },
    ),
    (
        "recycling_facility_receipt",
        "processed>received",
        {
            "code": "RFR-7",
            "facility_name": "GreenCycle sorting plant",
            "accepted_grams": 17900000,
            "recovery_bp": 8600,
            "gate_fee_cents": 210000,
            "received_on": "2027-07-04",
        },
    ),
    (
        "waste_broker_registration",
        "suspended>registered",
        {
            "code": "WBR-3",
            "broker_name": "Circular Trade Ltd",
            "country": "EG",
            "bond_cents": 2500000,
            "registered_on": "2027-01-15",
            "expires_on": "2029-01-14",
        },
    ),
    (
        "landfill_disposal_ticket",
        "buried>weighed",
        {
            "code": "LDT-8",
            "landfill_name": "East desert landfill",
            "buried_grams": 2400000,
            "tipping_cents": 96000,
            "disposed_on": "2027-07-05",
        },
    ),
    (
        "waste_rejection_notice",
        "returned>notified",
        {
            "reference": "WRN-2",
            "reason": "contaminated load",
            "returned_grams": 600000,
            "handling_cents": 135000,
            "issued_on": "2027-07-04",
        },
    ),
    (
        "scrap_metal_lot",
        "sold>graded",
        {
            "code": "SML-10",
            "metal_type": "copper scrap",
            "lot_grams": 9200000,
            "purity_bp": 9400,
            "sale_cents": 4850000,
            "graded_on": "2027-07-03",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_waste_shipments_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_waste_shipments_reports_exact(engine: Engine, seed) -> None:
    main = seed(
        "waste_shipment",
        reference="WST-R1",
        waste_stream="mixed packaging waste",
        waste_category="industrial",
        load_grams=18500000,
        freight_cents=380000,
    )
    excluded = seed(
        "waste_shipment",
        reference="WST-R2",
        waste_stream="hospital waste",
        waste_category="medical",
        load_grams=3200000,
        freight_cents=165000,
    )
    engine.transition(ACTOR, "waste_shipment", excluded["id"], "rejected")
    child = seed(
        "recycling_facility_receipt",
        waste_shipment=main["id"],
        code="RFR-R1",
        facility_name="GreenCycle sorting plant",
        accepted_grams=17900000,
        gate_fee_cents=210000,
    )
    for state in ("received", "processed", "closed"):
        engine.transition(ACTOR, "recycling_facility_receipt", child["id"], state)
    seed(
        "scrap_metal_lot",
        code="SML-R1",
        metal_type="copper scrap",
        lot_grams=9200000,
        sale_cents=4850000,
    )
    assert REGISTRY["waste-shipments-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "rejected": 1},
        "transfer_notes_by_state": {},
        "facility_receipts_by_state": {"closed": 1},
    }
    assert REGISTRY["waste-freight-by-category"](engine, ACTOR) == {
        "freight_cents_by_waste_category": {"industrial": 380000},
        "freight": 545000,
        "freight_known": 2,
    }
    assert REGISTRY["waste-disposal-costs"](engine, ACTOR) == {
        "closed_receipt_totals": {"gate_fee_cents": 210000, "accepted_grams": 17900000},
        "scrap_metal_sale_cents_by_state": {"received": 4850000},
    }
