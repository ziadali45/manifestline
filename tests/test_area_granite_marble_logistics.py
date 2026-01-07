"""Outcome tests for the granite_marble_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_granite_marble_logistics import (
    granite_marble_logistics_by_stone_kind,
    granite_marble_logistics_crate_costs,
    granite_marble_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("granite_marble_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_granite_marble_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_granite_marble_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "stone_consignment",
        {
            "reference": "STN-418-R1",
            "stone_kind": "granite",
            "product_form": "slab",
            "freight_cents": 2130000,
        },
        {
            "reference": "STN-418-R2",
            "stone_kind": "marble",
            "product_form": "slab",
            "freight_cents": 1490000,
        },
    )
    child = seed(
        "stone_slab_crate",
        stone_consignment=pid,
        code="SSC-19-R1",
        finish="polished",
        slab_count=12,
        crating_cents=187000,
    )
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "polished")
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "crated")
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "shipped")
    seed(
        "stone_slab_inspection",
        stone_consignment=pid,
        code="SSI-37-R1",
        inspection_cents=54000,
    )
    assert granite_marble_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "stone_slab_crate_by_finish": {"polished": 1},
        "stone_slab_inspection_by_state": {"scheduled": 1},
    }
    assert granite_marble_logistics_by_stone_kind(engine, ACTOR) == {
        "freight_cents_by_stone_kind": {"granite": 2130000},
        "freight_total_cents": 3620000,
        "freight_known": 2,
    }
    assert granite_marble_logistics_crate_costs(engine, ACTOR) == {
        "shipped_stone_slab_crate_totals": {
            "crating_cents": 187000,
            "slab_count": 12,
        },
        "inspection_cents_by_state": {"scheduled": 54000},
    }
