"""Outcome tests for the wood_pellet_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_wood_pellet_logistics import (
    wood_pellet_logistics_by_pellet_kind,
    wood_pellet_logistics_lot_costs,
    wood_pellet_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("wood_pellet_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_wood_pellet_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_wood_pellet_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "wood_pellet_shipment",
        {
            "reference": "WPL-427-R1",
            "pellet_kind": "industrial",
            "certification_class": "industrial_grade",
            "freight_cents": 864000,
        },
        {
            "reference": "WPL-427-R2",
            "pellet_kind": "residential",
            "certification_class": "industrial_grade",
            "freight_cents": 612500,
        },
    )
    child = seed(
        "wood_pellet_production_lot",
        wood_pellet_shipment=pid,
        code="WPPL-24-R1",
        mill_name="Baltic pellet mill",
        bag_count=3200,
        production_cents=529000,
    )
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "cooled")
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "screened")
    engine.transition(ACTOR, "wood_pellet_production_lot", child["id"], "bagged")
    seed(
        "wood_pellet_quality_certificate",
        wood_pellet_shipment=pid,
        code="WPQC-33-R1",
        test_cents=64000,
    )
    assert wood_pellet_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_mill_name": {
            "Baltic pellet mill": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert wood_pellet_logistics_by_pellet_kind(engine, ACTOR) == {
        "by_pellet_kind": {
            "industrial": 864000,
        },
        "freight_total_cents": 1476500,
        "freight_known": 2,
    }
    assert wood_pellet_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "production_cents": 529000,
            "bag_count": 3200,
        },
        "assay_cents_by_state": {
            "sampled": 64000,
        },
    }
