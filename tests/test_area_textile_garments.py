"""Outcome tests for the textile_garments catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_textile_garments import REGISTRY

BEHAVIOUR_CASES = (
    (
        "garment_shipment",
        "delivered>packed",
        {
            "reference": "GS-100",
            "brand": "Nile Apparel",
            "garment_type": "shirts",
            "carton_count": 420,
            "piece_count": 10080,
            "freight_cents": 540000,
            "dispatch_on": "2027-04-01",
            "delivery_on": "2027-04-28",
        },
    ),
    (
        "fabric_lot",
        "accepted>inspected",
        {
            "code": "FL-7",
            "fabric_name": "cotton poplin",
            "composition": "100% cotton",
            "roll_count": 180,
            "net_grams": 4500000,
            "cost_cents": 920000,
            "received_on": "2027-03-12",
        },
    ),
    (
        "garment_inspection",
        "passed>in_progress",
        {
            "code": "GI-3",
            "inspector": "M. Adel",
            "sample_count": 315,
            "defect_count": 6,
            "pass_bp": 9810,
            "fee_cents": 85000,
            "inspected_on": "2027-03-20",
        },
    ),
    (
        "garment_carton_pack",
        "packed>packing",
        {
            "code": "GCP-9",
            "carton_label": "CTN-001",
            "piece_count": 24,
            "gross_grams": 18500,
            "length_mm": 600,
            "packing_cents": 1250,
            "packed_on": "2027-03-25",
        },
    ),
    (
        "garment_hanger_load",
        "in_transit>loaded",
        {
            "code": "GHL-2",
            "garment_count": 2400,
            "rail_count": 40,
            "freight_cents": 310000,
            "load_on": "2027-04-01",
        },
    ),
    (
        "textile_lab_test",
        "passed>testing",
        {
            "code": "TLT-5",
            "test_name": "colour fastness",
            "lab_name": "Delta Textile Lab",
            "result_bp": 9500,
            "fee_cents": 42000,
            "tested_on": "2027-03-15",
        },
    ),
    (
        "garment_rework_order",
        "completed>approved",
        {
            "code": "GRO-4",
            "defect_type": "loose stitching",
            "piece_count": 96,
            "rework_cents": 48000,
            "due_on": "2027-03-30",
        },
    ),
    (
        "garment_distribution_plan",
        "dispatched>allocated",
        {
            "code": "GDP-6",
            "store_name": "Hamburg flagship",
            "carton_count": 120,
            "allocation_bp": 2857,
            "distribution_cents": 96000,
            "dispatch_on": "2027-05-02",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_textile_garments_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_textile_garments_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "garment_shipment",
        reference="GS-R1",
        brand="Nile Apparel",
        garment_type="shirts",
        carton_count=420,
        freight_cents=500000,
    )
    cancelled = seed(
        "garment_shipment",
        reference="GS-R2",
        brand="Nile Apparel",
        garment_type="dresses",
        carton_count=100,
        freight_cents=200000,
    )
    engine.transition(ACTOR, "garment_shipment", cancelled["id"], "cancelled")
    rework = seed(
        "garment_rework_order",
        garment_shipment=shipment["id"],
        code="GRO-R1",
        defect_type="loose stitching",
        piece_count=96,
        rework_cents=48000,
    )
    for state in ("approved", "reworking", "completed"):
        engine.transition(ACTOR, "garment_rework_order", rework["id"], state)
    seed(
        "garment_inspection",
        garment_shipment=shipment["id"],
        code="GI-R1",
        sample_count=315,
        fee_cents=85000,
    )
    assert REGISTRY["textile-garment-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "cancelled": 1},
        "inspections_by_state": {"scheduled": 1},
        "rework_orders_by_state": {"completed": 1},
    }
    assert REGISTRY["textile-freight-by-garment-type"](engine, ACTOR) == {
        "freight_cents_by_garment_type": {"shirts": 500000},
        "freight": 700000,
        "freight_known": 2,
    }
    assert REGISTRY["textile-rework-costs"](engine, ACTOR) == {
        "completed_rework_totals": {"rework_cents": 48000, "piece_count": 96},
        "inspection_fee_cents_by_state": {"scheduled": 85000},
    }
