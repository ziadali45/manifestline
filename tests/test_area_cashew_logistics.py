"""Outcome tests for the cashew_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cashew_logistics import (
    cashew_logistics_by_kernel_grade,
    cashew_logistics_pipeline,
    cashew_logistics_raw_nut_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("cashew_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_cashew_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cashew_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cashew_consignment",
        {
            "reference": "CSH-214-R1",
            "kernel_grade": "w320",
            "process_kind": "roasted",
            "freight_cents": 1485000,
        },
        {
            "reference": "CSH-214-R2",
            "kernel_grade": "w240",
            "process_kind": "raw",
            "freight_cents": 1095000,
        },
    )
    child = seed(
        "cashew_raw_nut_lot",
        cashew_consignment=pid,
        code="CRN-21-R1",
        supplier_name="Kollam raw cashew supplier",
        bag_count=320,
        raw_weight_grams=256000000,
        lot_cents=312000,
    )
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "dried")
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "shelled")
    engine.transition(ACTOR, "cashew_raw_nut_lot", child["id"], "peeled")
    seed(
        "cashew_kernel_grading",
        cashew_consignment=pid,
        code="CKG-30-R1",
        grading_cents=58000,
    )
    assert cashew_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "cashew_raw_nut_lot_by_supplier_name": {"Kollam raw cashew supplier": 1},
        "cashew_kernel_grading_by_state": {"sampled": 1},
    }
    assert cashew_logistics_by_kernel_grade(engine, ACTOR) == {
        "freight_cents_by_kernel_grade": {"w320": 1485000},
        "freight_total_cents": 2580000,
        "freight_known": 2,
    }
    assert cashew_logistics_raw_nut_lot_costs(engine, ACTOR) == {
        "peeled_cashew_raw_nut_lot_totals": {
            "lot_cents": 312000,
            "bag_count": 320,
        },
        "grading_cents_by_state": {"sampled": 58000},
    }
