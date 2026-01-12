"""Outcome tests for the ship_recycling_operations catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ship_recycling_operations import (
    ship_recycling_operations_by_vessel_kind,
    ship_recycling_operations_pipeline,
    ship_recycling_operations_steel_lot_costs,
)

BEHAVIOUR_CASES = guide_behaviour_cases("ship_recycling_operations")


@area_cases(BEHAVIOUR_CASES)
def test_ship_recycling_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ship_recycling_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ship_recycling_project",
        {
            "reference": "SRP-088-R1",
            "vessel_kind": "bulk_carrier",
            "freight_cents": 1740000,
        },
        {
            "reference": "SRP-088-R2",
            "vessel_kind": "tanker",
            "freight_cents": 2210000,
        },
    )
    child = seed(
        "ship_recycling_steel_lot",
        ship_recycling_project=pid,
        code="SRSL-26-R1",
        steel_form="rerollable",
        lot_weight_grams=2400000000,
        lot_cents=684000,
    )
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "sorted")
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "weighed")
    engine.transition(ACTOR, "ship_recycling_steel_lot", child["id"], "shipped")
    seed(
        "ship_recycling_inventory",
        ship_recycling_project=pid,
        code="SRI-17-R1",
        inventory_cents=196000,
    )
    assert ship_recycling_operations_pipeline(engine, ACTOR) == {
        "projects_by_state": {"contracted": 1, "cancelled": 1},
        "ship_recycling_steel_lot_by_steel_form": {"rerollable": 1},
        "ship_recycling_inventory_by_state": {"surveyed": 1},
    }
    assert ship_recycling_operations_by_vessel_kind(engine, ACTOR) == {
        "freight_cents_by_vessel_kind": {"bulk_carrier": 1740000},
        "freight_total_cents": 3950000,
        "freight_known": 2,
    }
    assert ship_recycling_operations_steel_lot_costs(engine, ACTOR) == {
        "shipped_ship_recycling_steel_lot_totals": {
            "lot_cents": 684000,
            "lot_weight_grams": 2400000000,
        },
        "inventory_cents_by_state": {"surveyed": 196000},
    }
