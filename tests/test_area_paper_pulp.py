"""Outcome tests for the paper_pulp catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_paper_pulp import REGISTRY

BEHAVIOUR_CASES = (
    (
        "pulp_shipment",
        "delivered>loaded",
        {
            "reference": "PLP-400",
            "pulp_grade": "bleached_softwood",
            "bale_count": 420,
            "freight_cents": 510000,
            "dispatch_on": "2027-08-01",
            "arrival_on": "2027-08-12",
        },
    ),
    (
        "paper_reel_lot",
        "dispatched>wrapped",
        {
            "code": "PRL-12",
            "reel_count": 64,
            "reel_width_mm": 1600,
            "grammage_gsm": 80,
            "value_cents": 2950000,
            "produced_on": "2027-07-25",
        },
    ),
    (
        "pulp_moisture_test",
        "passed>testing",
        {
            "code": "PMT-6",
            "moisture_bp": 1020,
            "sample_count": 20,
            "lab_name": "Fibre Quality Lab",
            "fee_cents": 47000,
            "tested_on": "2027-07-28",
        },
    ),
    (
        "paper_mill_order",
        "in_production>confirmed",
        {
            "code": "PMO-9",
            "mill_name": "Nile Paper Mills",
            "paper_grade": "offset 80gsm",
            "ordered_grams": 120000000,
            "order_value_cents": 9800000,
            "due_on": "2027-09-01",
        },
    ),
    (
        "recycled_fibre_intake",
        "graded>received",
        {
            "code": "RFI-4",
            "supplier_name": "City Paper Recovery",
            "intake_grams": 34000000,
            "contamination_bp": 350,
            "purchase_cents": 1360000,
            "received_on": "2027-07-20",
        },
    ),
    (
        "reel_damage_claim",
        "settled>surveyed",
        {
            "reference": "RDC-3",
            "damaged_reels": 5,
            "claim_cents": 230000,
            "surveyor": "H. Nasser",
            "raised_on": "2027-08-13",
        },
    ),
    (
        "paper_roll_stock_lot",
        "reserved>stored",
        {
            "code": "PRS-7",
            "warehouse_name": "October paper warehouse",
            "roll_count": 128,
            "stock_grams": 96000000,
            "storage_cents": 175000,
            "counted_on": "2027-08-01",
        },
    ),
    (
        "pulp_quality_certificate",
        "issued>testing",
        {
            "code": "PQC-5",
            "brightness_bp": 8900,
            "viscosity_count": 820,
            "issuer": "Fibre Quality Lab",
            "fee_cents": 61000,
            "issued_on": "2027-07-29",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_paper_pulp_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_paper_pulp_reports_exact(engine: Engine, seed) -> None:
    main = seed(
        "pulp_shipment",
        reference="PLP-R1",
        pulp_grade="bleached_softwood",
        bale_count=420,
        freight_cents=510000,
    )
    excluded = seed(
        "pulp_shipment",
        reference="PLP-R2",
        pulp_grade="recycled",
        bale_count=150,
        freight_cents=190000,
    )
    engine.transition(ACTOR, "pulp_shipment", excluded["id"], "rejected")
    child = seed(
        "reel_damage_claim",
        pulp_shipment=main["id"],
        reference="RDC-R1",
        damaged_reels=5,
        claim_cents=230000,
    )
    for state in ("surveyed", "settled", "closed"):
        engine.transition(ACTOR, "reel_damage_claim", child["id"], state)
    seed(
        "paper_reel_lot",
        pulp_shipment=main["id"],
        code="PRL-R1",
        reel_count=64,
        value_cents=2950000,
    )
    assert REGISTRY["paper-pulp-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "rejected": 1},
        "reel_lots_by_state": {"produced": 1},
        "damage_claims_by_state": {"closed": 1},
    }
    assert REGISTRY["pulp-freight-by-grade"](engine, ACTOR) == {
        "freight_cents_by_pulp_grade": {"bleached_softwood": 510000},
        "freight": 700000,
        "freight_known": 2,
    }
    assert REGISTRY["paper-damage-costs"](engine, ACTOR) == {
        "closed_claim_totals": {"claim_cents": 230000, "damaged_reels": 5},
        "reel_lot_value_cents_by_state": {"produced": 2950000},
    }
