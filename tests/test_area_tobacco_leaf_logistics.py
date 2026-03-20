"""Outcome tests for the tobacco_leaf_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_tobacco_leaf_logistics import (
    tobacco_leaf_logistics_by_leaf_kind,
    tobacco_leaf_logistics_case_pack_costs,
    tobacco_leaf_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("tobacco_leaf_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_tobacco_leaf_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_tobacco_leaf_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "tobacco_leaf_consignment",
        {
            "reference": "TOB-127-R1",
            "leaf_kind": "flue_cured",
            "pack_form": "case",
            "freight_cents": 1580000,
        },
        {
            "reference": "TOB-127-R2",
            "leaf_kind": "burley",
            "pack_form": "case",
            "freight_cents": 1010000,
        },
    )
    child = seed(
        "tobacco_leaf_case_pack",
        tobacco_leaf_consignment=pid,
        code="TCP-15-R1",
        grade_name="Orange leaf grade two",
        case_count=160,
        packing_cents=167000,
    )
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "pressed")
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "cased")
    engine.transition(ACTOR, "tobacco_leaf_case_pack", child["id"], "shipped")
    seed(
        "tobacco_leaf_moisture_test",
        tobacco_leaf_consignment=pid,
        code="TMT-24-R1",
        test_cents=39000,
    )
    assert tobacco_leaf_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "tobacco_leaf_case_pack_by_grade_name": {"Orange leaf grade two": 1},
        "tobacco_leaf_moisture_test_by_state": {"sampled": 1},
    }
    assert tobacco_leaf_logistics_by_leaf_kind(engine, ACTOR) == {
        "freight_cents_by_leaf_kind": {"flue_cured": 1580000},
        "freight_total_cents": 2590000,
        "freight_known": 2,
    }
    assert tobacco_leaf_logistics_case_pack_costs(engine, ACTOR) == {
        "shipped_tobacco_leaf_case_pack_totals": {
            "packing_cents": 167000,
            "case_count": 160,
        },
        "test_cents_by_state": {"sampled": 39000},
    }
