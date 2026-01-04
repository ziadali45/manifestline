"""Outcome tests for the potash_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_potash_logistics import (
    potash_logistics_by_potash_kind,
    potash_logistics_pipeline,
    potash_logistics_potash_granular_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("potash_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_potash_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_potash_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "potash_consignment",
        {
            "reference": "POT-603-R1",
            "potash_kind": "mop",
            "grade_class": "granular",
            "freight_cents": 1190000,
        },
        {
            "reference": "POT-604-R2",
            "potash_kind": "sop",
            "grade_class": "granular",
            "freight_cents": 880000,
        },
    )
    child = seed(
        "potash_granular_lot",
        potash_consignment=pid,
        code="PGL-19-R1",
        mine_name="Esterhazy potash mine",
        wagon_count=110,
        lot_cents=391000,
    )
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "screened")
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "loaded")
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "shipped")
    seed(
        "potash_k2o_assay",
        potash_consignment=pid,
        code="PKA-27-R1",
        test_cents=47000,
    )
    assert potash_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "potash_granular_lot_by_mine_name": {"Esterhazy potash mine": 1},
        "potash_k2o_assay_by_state": {"sampled": 1},
    }
    assert potash_logistics_by_potash_kind(engine, ACTOR) == {
        "freight_cents_by_potash_kind": {"mop": 1190000},
        "freight_total_cents": 2070000,
        "freight_known": 2,
    }
    assert potash_logistics_potash_granular_lot_costs(engine, ACTOR) == {
        "shipped_potash_granular_lot_totals": {
            "lot_cents": 391000,
            "wagon_count": 110,
        },
        "test_cents_by_state": {"sampled": 47000},
    }
