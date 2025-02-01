"""Outcome tests for the floriculture_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_floriculture_logistics import (
    floriculture_logistics_by_flower_kind,
    floriculture_logistics_grading_costs,
    floriculture_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "floriculture_consignment",
        "delivered>cooled",
        {
            "reference": "FLO-830",
            "flower_kind": "rose",
            "channel": "auction",
            "stem_count": 48000,
            "freight_cents": 1640000,
            "ship_on": "2027-10-14",
        },
    ),
    (
        "floriculture_quality_grade",
        "passed>graded",
        {
            "code": "FQG-36",
            "grade": "premium",
            "bunch_count": 2400,
            "defect_bp": 210,
            "grading_cents": 58000,
            "graded_on": "2027-10-12",
        },
    ),
    (
        "floriculture_cold_room",
        "dispatched>precooled",
        {
            "code": "FCR-19",
            "room_name": "Aalsmeer cold room four",
            "crate_count": 320,
            "humidity_bp": 8500,
            "storage_cents": 47000,
            "stored_on": "2027-10-13",
        },
    ),
    (
        "floriculture_bunching_run",
        "dispatched>bunched",
        {
            "code": "FBR-58",
            "stems_per_bunch": 10,
            "run_bunch_count": 4800,
            "sleeve_count": 4650,
            "bunching_cents": 112000,
            "bunched_on": "2027-10-13",
        },
    ),
    (
        "floriculture_auction_lot",
        "collected>bid",
        {
            "code": "FAL-74",
            "auction_name": "Royal Flora auction clock",
            "lot_count": 96,
            "reserve_cents": 185000,
            "commission_bp": 450,
            "auction_fee_cents": 93000,
            "listed_on": "2027-10-14",
        },
    ),
    (
        "floriculture_vase_life_test",
        "passed>conditioned",
        {
            "code": "FVT-25",
            "sample_count": 60,
            "vase_days": 9,
            "wilting_bp": 1400,
            "test_cents": 34000,
            "observed_on": "2027-10-11",
        },
    ),
    (
        "floriculture_delivery_round",
        "signed>routed",
        {
            "code": "FDR-66",
            "florist_name": "Petal and Stem florists",
            "drop_count": 14,
            "bucket_count": 210,
            "delivery_cents": 76000,
            "delivered_on": "2027-10-15",
        },
    ),
    (
        "floriculture_phytosanitary_certificate",
        "issued>inspected",
        {
            "code": "FPC-41",
            "pest_kind": "none_found",
            "sample_count": 80,
            "infestation_bp": 0,
            "certificate_cents": 26000,
            "applied_on": "2027-10-12",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_floriculture_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_floriculture_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "floriculture_consignment",
        {
            "reference": "FLO-830-R1",
            "flower_kind": "rose",
            "channel": "auction",
            "freight_cents": 1640000,
        },
        {
            "reference": "FLO-830-R2",
            "flower_kind": "tulip",
            "channel": "wholesale",
            "freight_cents": 572000,
        },
    )
    child = seed(
        "floriculture_quality_grade",
        floriculture_consignment=pid,
        code="FQG-36-R1",
        grade="premium",
        bunch_count=2400,
        grading_cents=58000,
    )
    engine.transition(ACTOR, "floriculture_quality_grade", child["id"], "graded")
    engine.transition(ACTOR, "floriculture_quality_grade", child["id"], "passed")
    seed(
        "floriculture_phytosanitary_certificate",
        floriculture_consignment=pid,
        code="FPC-41-R1",
        pest_kind="none_found",
        certificate_cents=26000,
    )
    assert floriculture_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "floriculture_quality_grade_by_grade": {"premium": 1},
        "floriculture_phytosanitary_certificate_by_state": {"applied": 1},
    }
    assert floriculture_logistics_by_flower_kind(engine, ACTOR) == {
        "freight_cents_by_flower_kind": {"rose": 1640000},
        "freight_total_cents": 2212000,
        "freight_known": 2,
    }
    assert floriculture_logistics_grading_costs(engine, ACTOR) == {
        "passed_floriculture_quality_grade_totals": {"grading_cents": 58000, "bunch_count": 2400},
        "certificate_cents_by_state": {"applied": 26000},
    }
