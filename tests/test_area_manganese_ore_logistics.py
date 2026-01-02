"""Outcome tests for the manganese_ore_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_manganese_ore_logistics import (
    manganese_ore_logistics_by_ore_kind,
    manganese_ore_logistics_pipeline,
    manganese_ore_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("manganese_ore_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_manganese_ore_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_manganese_ore_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "manganese_ore_consignment",
        {
            "reference": "MNO-743-R1",
            "ore_kind": "lump_ore",
            "grade_class": "high_grade",
            "freight_cents": 3675000,
        },
        {
            "reference": "MNO-743-R2",
            "ore_kind": "fines",
            "grade_class": "high_grade",
            "freight_cents": 2580000,
        },
    )
    child = seed(
        "manganese_ore_stockpile_lot",
        manganese_ore_consignment=pid,
        code="MOSL-13-R1",
        mine_name="Kalahari manganese mine",
        pile_count=11,
        lot_cents=764000,
    )
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "crushed")
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "screened")
    engine.transition(ACTOR, "manganese_ore_stockpile_lot", child["id"], "loaded")
    seed(
        "manganese_ore_assay_certificate",
        manganese_ore_consignment=pid,
        code="MOAC-25-R1",
        assay_cents=98700,
    )
    assert manganese_ore_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "stockpile_lot_by_mine_name": {"Kalahari manganese mine": 1},
        "assays_by_state": {"sampled": 1},
    }
    assert manganese_ore_logistics_by_ore_kind(engine, ACTOR) == {
        "freight_cents_by_ore_kind": {"lump_ore": 3675000},
        "freight_total_cents": 6255000,
        "freight_known": 2,
    }
    assert manganese_ore_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_stockpile_lot_totals": {
            "lot_cents": 764000,
            "pile_count": 11,
        },
        "assay_cents_by_state": {"sampled": 98700},
    }
