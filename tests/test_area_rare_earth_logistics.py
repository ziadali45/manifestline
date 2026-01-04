"""Outcome tests for the rare_earth_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_rare_earth_logistics import (
    rare_earth_logistics_by_oxide_kind,
    rare_earth_logistics_pipeline,
    rare_earth_logistics_rare_earth_oxide_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("rare_earth_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_rare_earth_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_rare_earth_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rare_earth_consignment",
        {
            "reference": "REE-317-R1",
            "oxide_kind": "neodymium",
            "separation_stage": "separated_oxide",
            "freight_cents": 2210000,
        },
        {
            "reference": "REE-318-R2",
            "oxide_kind": "dysprosium",
            "separation_stage": "separated_oxide",
            "freight_cents": 1640000,
        },
    )
    child = seed(
        "rare_earth_oxide_lot",
        rare_earth_consignment=pid,
        code="REOL-13-R1",
        refinery_name="Kuantan separation refinery",
        drum_count=190,
        lot_cents=486000,
    )
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "sealed")
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "loaded")
    engine.transition(ACTOR, "rare_earth_oxide_lot", child["id"], "shipped")
    seed(
        "rare_earth_purity_assay",
        rare_earth_consignment=pid,
        code="REPA-21-R1",
        test_cents=142000,
    )
    assert rare_earth_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "rare_earth_oxide_lot_by_refinery_name": {"Kuantan separation refinery": 1},
        "rare_earth_purity_assay_by_state": {"sampled": 1},
    }
    assert rare_earth_logistics_by_oxide_kind(engine, ACTOR) == {
        "freight_cents_by_oxide_kind": {"neodymium": 2210000},
        "freight_total_cents": 3850000,
        "freight_known": 2,
    }
    assert rare_earth_logistics_rare_earth_oxide_lot_costs(engine, ACTOR) == {
        "shipped_rare_earth_oxide_lot_totals": {
            "lot_cents": 486000,
            "drum_count": 190,
        },
        "test_cents_by_state": {"sampled": 142000},
    }
