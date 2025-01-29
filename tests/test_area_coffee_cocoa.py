"""Outcome tests for the coffee_cocoa catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_coffee_cocoa import REGISTRY

BEHAVIOUR_CASES = (
    (
        "coffee_cocoa_shipment",
        "delivered>graded",
        {
            "reference": "CC-100",
            "commodity": "coffee",
            "origin_country": "Ethiopia",
            "bag_count": 320,
            "net_weight_grams": 19200000,
            "freight_cents": 720000,
            "harvest_on": "2027-01-20",
            "ship_on": "2027-04-06",
        },
    ),
    (
        "coffee_cupping_session",
        "scored>cupping",
        {
            "code": "CS-7",
            "lab_name": "Addis cupping lab",
            "sample_count": 12,
            "score_bp": 8450,
            "fee_cents": 95000,
            "cupped_on": "2027-03-18",
        },
    ),
    (
        "cocoa_fermentation_lot",
        "export_ready>drying",
        {
            "code": "CF-4",
            "farm_name": "Kumasi estate",
            "box_count": 40,
            "turned_count": 6,
            "moisture_bp": 720,
            "cost_cents": 140000,
            "started_on": "2027-02-11",
        },
    ),
    (
        "coffee_bag_marking_job",
        "completed>marking",
        {
            "code": "BM-9",
            "stencil_text": "YIRGACHEFFE G1",
            "bag_count": 320,
            "marking_cents": 48000,
            "marked_on": "2027-03-25",
            "food_safe_ink": True,
        },
    ),
    (
        "cocoa_quality_claim",
        "settled>inspecting",
        {
            "code": "QC-3",
            "defect": "mould",
            "affected_bag_count": 18,
            "claim_cents": 260000,
            "raised_on": "2027-04-14",
        },
    ),
    (
        "coffee_stock_receipt",
        "released>received",
        {
            "code": "SR-6",
            "warehouse_name": "Hamburg coffee store",
            "bag_count": 320,
            "weight_grams": 19200000,
            "storage_cents": 210000,
            "received_on": "2027-04-28",
        },
    ),
    (
        "bean_moisture_test",
        "reported>testing",
        {
            "code": "MT-2",
            "lab_name": "Djibouti bean lab",
            "moisture_bp": 1080,
            "sample_grams": 500,
            "fee_cents": 35000,
            "tested_on": "2027-03-20",
            "passed": True,
        },
    ),
    (
        "export_contract_lot",
        "fulfilled>signed",
        {
            "code": "EC-8",
            "buyer_name": "Nord Roast GmbH",
            "commodity": "coffee",
            "contract_bag_count": 640,
            "price_cents": 9600000,
            "signed_on": "2027-02-01",
            "shipment_window_on": "2027-04-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_coffee_cocoa_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_coffee_cocoa_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "coffee_cocoa_shipment",
        reference="CC-R1",
        commodity="coffee",
        origin_country="Ethiopia",
        bag_count=320,
        freight_cents=720000,
    )
    rejected = seed(
        "coffee_cocoa_shipment",
        reference="CC-R2",
        commodity="cocoa",
        origin_country="Ghana",
        bag_count=200,
        freight_cents=410000,
    )
    engine.transition(ACTOR, "coffee_cocoa_shipment", rejected["id"], "rejected")
    session = seed(
        "coffee_cupping_session",
        coffee_cocoa_shipment=shipment["id"],
        code="CS-R1",
        lab_name="Addis cupping lab",
        sample_count=12,
        score_bp=8450,
        fee_cents=95000,
    )
    for state in ("cupping", "scored"):
        engine.transition(ACTOR, "coffee_cupping_session", session["id"], state)
    seed(
        "cocoa_quality_claim",
        coffee_cocoa_shipment=shipment["id"],
        code="QC-R1",
        defect="mould",
        affected_bag_count=18,
        claim_cents=260000,
    )
    assert REGISTRY["coffee-cocoa-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "rejected": 1},
        "cupping_sessions_by_state": {"scored": 1},
        "quality_claims_by_state": {"raised": 1},
    }
    assert REGISTRY["coffee-freight-by-commodity"](engine, ACTOR) == {
        "freight_cents_by_commodity": {"coffee": 720000},
        "freight": 1130000,
        "freight_known": 2,
    }
    assert REGISTRY["coffee-quality-costs"](engine, ACTOR) == {
        "scored_cupping_totals": {"score_bp": 8450, "fee_cents": 95000},
        "claim_cents_by_state": {"raised": 260000},
    }
