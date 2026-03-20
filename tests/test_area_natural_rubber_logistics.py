"""Outcome tests for the natural_rubber_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_natural_rubber_logistics import (
    natural_rubber_logistics_bale_lot_costs,
    natural_rubber_logistics_by_rubber_grade,
    natural_rubber_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("natural_rubber_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_natural_rubber_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_natural_rubber_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "natural_rubber_consignment",
        {
            "reference": "NRB-208-R1",
            "rubber_grade": "tsr20",
            "pack_form": "bale",
            "freight_cents": 1690000,
        },
        {
            "reference": "NRB-208-R2",
            "rubber_grade": "rss3",
            "pack_form": "bale",
            "freight_cents": 1120000,
        },
    )
    child = seed(
        "natural_rubber_bale_lot",
        natural_rubber_consignment=pid,
        code="NRBL-14-R1",
        wrap_kind="polythene",
        bale_count=315,
        lot_cents=342000,
    )
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "wrapped")
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "palletised")
    engine.transition(ACTOR, "natural_rubber_bale_lot", child["id"], "shipped")
    seed(
        "natural_rubber_dirt_content_test",
        natural_rubber_consignment=pid,
        code="NRDT-23-R1",
        test_cents=51000,
    )
    assert natural_rubber_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "natural_rubber_bale_lot_by_wrap_kind": {"polythene": 1},
        "natural_rubber_dirt_content_test_by_state": {"sampled": 1},
    }
    assert natural_rubber_logistics_by_rubber_grade(engine, ACTOR) == {
        "freight_cents_by_rubber_grade": {"tsr20": 1690000},
        "freight_total_cents": 2810000,
        "freight_known": 2,
    }
    assert natural_rubber_logistics_bale_lot_costs(engine, ACTOR) == {
        "shipped_natural_rubber_bale_lot_totals": {
            "lot_cents": 342000,
            "bale_count": 315,
        },
        "test_cents_by_state": {"sampled": 51000},
    }
