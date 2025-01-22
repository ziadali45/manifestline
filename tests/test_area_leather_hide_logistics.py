"""Outcome tests for the leather_hide_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_leather_hide_logistics import (
    leather_hide_logistics_by_hide_kind,
    leather_hide_logistics_pallet_lot_costs,
    leather_hide_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "leather_hide_consignment",
        "delivered>loaded",
        {
            "reference": "LTH-194",
            "hide_kind": "bovine",
            "process_stage": "wet_blue",
            "pallet_count": 72,
            "freight_cents": 1410000,
            "ship_on": "2028-04-10",
        },
    ),
    (
        "leather_hide_pallet_lot",
        "shipped>stacked",
        {
            "code": "LHPL-17",
            "grade_name": "Selection grade two",
            "hide_count": 540,
            "lot_weight_grams": 486000000,
            "lot_cents": 298000,
            "packed_on": "2028-04-07",
        },
    ),
    (
        "leather_hide_grading_inspection",
        "regraded>inspected",
        {
            "code": "LHGI-26",
            "defect_count": 17,
            "thickness_mm": 2,
            "inspection_cents": 66000,
            "inspected_on": "2028-04-06",
        },
    ),
    (
        "leather_wet_blue_drum_batch",
        "failed>tanning",
        {
            "code": "LWDB-35",
            "tannery_name": "Riverside tannery",
            "hide_count": 1080,
            "chrome_content_bp": 390,
            "tanning_cents": 224000,
            "tanned_on": "2028-04-02",
        },
    ),
    (
        "leather_salted_hide_cure",
        "spoiled>stacked",
        {
            "code": "LSHC-44",
            "salt_grams": 54000000,
            "cure_days": 21,
            "curing_cents": 97000,
            "salted_on": "2028-03-18",
        },
    ),
    (
        "leather_chrome_compliance_test",
        "retested>analysed",
        {
            "code": "LCCT-53",
            "hexavalent_chrome_bp": 1,
            "sample_count": 10,
            "test_cents": 58000,
            "tested_on": "2028-04-05",
        },
    ),
    (
        "leather_warehouse_receipt",
        "damaged>received",
        {
            "code": "LWR-62",
            "warehouse_name": "Tannery district warehouse",
            "pallet_count": 72,
            "stored_weight_grams": 1944000000,
            "storage_cents": 103000,
            "received_on": "2028-04-11",
        },
    ),
    (
        "leather_traceability_declaration",
        "rejected>mapped",
        {
            "code": "LTD-71",
            "farm_count": 86,
            "traced_share_bp": 8800,
            "declaration_cents": 49000,
            "verified_on": "2028-04-04",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_leather_hide_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_leather_hide_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "leather_hide_consignment",
        {
            "reference": "LTH-194-R1",
            "hide_kind": "bovine",
            "process_stage": "wet_blue",
            "freight_cents": 1410000,
        },
        {
            "reference": "LTH-194-R2",
            "hide_kind": "sheep",
            "process_stage": "wet_blue",
            "freight_cents": 830000,
        },
    )
    child = seed(
        "leather_hide_pallet_lot",
        leather_hide_consignment=pid,
        code="LHPL-17-R1",
        grade_name="Selection grade two",
        hide_count=540,
        lot_cents=298000,
    )
    engine.transition(ACTOR, "leather_hide_pallet_lot", child["id"], "stacked")
    engine.transition(ACTOR, "leather_hide_pallet_lot", child["id"], "wrapped")
    engine.transition(ACTOR, "leather_hide_pallet_lot", child["id"], "shipped")
    seed(
        "leather_hide_grading_inspection",
        leather_hide_consignment=pid,
        code="LHGI-26-R1",
        inspection_cents=66000,
    )
    assert leather_hide_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "leather_hide_pallet_lot_by_grade_name": {"Selection grade two": 1},
        "leather_hide_grading_inspection_by_state": {"scheduled": 1},
    }
    assert leather_hide_logistics_by_hide_kind(engine, ACTOR) == {
        "freight_cents_by_hide_kind": {"bovine": 1410000},
        "freight_total_cents": 2240000,
        "freight_known": 2,
    }
    assert leather_hide_logistics_pallet_lot_costs(engine, ACTOR) == {
        "shipped_leather_hide_pallet_lot_totals": {
            "lot_cents": 298000,
            "hide_count": 540,
        },
        "inspection_cents_by_state": {"scheduled": 66000},
    }
