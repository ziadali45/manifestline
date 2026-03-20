"""Outcome tests for the phosphate_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_phosphate_logistics import (
    phosphate_logistics_by_phosphate_kind,
    phosphate_logistics_phosphate_rock_lot_costs,
    phosphate_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("phosphate_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_phosphate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_phosphate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "phosphate_consignment",
        {
            "reference": "PHO-512-R1",
            "phosphate_kind": "rock",
            "grade_class": "premium",
            "freight_cents": 1740000,
        },
        {
            "reference": "PHO-513-R2",
            "phosphate_kind": "dap",
            "grade_class": "premium",
            "freight_cents": 1290000,
        },
    )
    child = seed(
        "phosphate_rock_lot",
        phosphate_consignment=pid,
        code="PRL-17-R1",
        mine_name="Khouribga phosphate mine",
        parcel_count=7,
        lot_cents=664000,
    )
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "crushed")
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "loaded")
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "shipped")
    seed(
        "phosphate_p2o5_assay",
        phosphate_consignment=pid,
        code="PPA-25-R1",
        test_cents=61000,
    )
    assert phosphate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "phosphate_rock_lot_by_mine_name": {"Khouribga phosphate mine": 1},
        "phosphate_p2o5_assay_by_state": {"sampled": 1},
    }
    assert phosphate_logistics_by_phosphate_kind(engine, ACTOR) == {
        "freight_cents_by_phosphate_kind": {"rock": 1740000},
        "freight_total_cents": 3030000,
        "freight_known": 2,
    }
    assert phosphate_logistics_phosphate_rock_lot_costs(engine, ACTOR) == {
        "shipped_phosphate_rock_lot_totals": {
            "lot_cents": 664000,
            "parcel_count": 7,
        },
        "test_cents_by_state": {"sampled": 61000},
    }
