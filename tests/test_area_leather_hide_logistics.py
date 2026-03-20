"""Outcome tests for the leather_hide_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_leather_hide_logistics import (
    leather_hide_logistics_by_hide_kind,
    leather_hide_logistics_pallet_lot_costs,
    leather_hide_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("leather_hide_logistics")


@area_cases(BEHAVIOUR_CASES)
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
