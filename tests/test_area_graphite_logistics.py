"""Outcome tests for the graphite_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_graphite_logistics import (
    graphite_logistics_by_graphite_kind,
    graphite_logistics_graphite_flake_lot_costs,
    graphite_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("graphite_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_graphite_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_graphite_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "graphite_consignment",
        {
            "reference": "GRA-428-R1",
            "graphite_kind": "flake",
            "mesh_class": "medium",
            "freight_cents": 860000,
        },
        {
            "reference": "GRA-429-R2",
            "graphite_kind": "synthetic",
            "mesh_class": "medium",
            "freight_cents": 620000,
        },
    )
    child = seed(
        "graphite_flake_lot",
        graphite_consignment=pid,
        code="GFL-15-R1",
        mine_name="Balama graphite mine",
        bag_count=600,
        lot_cents=238000,
    )
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "bagged")
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "palletised")
    engine.transition(ACTOR, "graphite_flake_lot", child["id"], "shipped")
    seed(
        "graphite_carbon_assay",
        graphite_consignment=pid,
        code="GCA-23-R1",
        test_cents=54000,
    )
    assert graphite_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "graphite_flake_lot_by_mine_name": {"Balama graphite mine": 1},
        "graphite_carbon_assay_by_state": {"sampled": 1},
    }
    assert graphite_logistics_by_graphite_kind(engine, ACTOR) == {
        "freight_cents_by_graphite_kind": {"flake": 860000},
        "freight_total_cents": 1480000,
        "freight_known": 2,
    }
    assert graphite_logistics_graphite_flake_lot_costs(engine, ACTOR) == {
        "shipped_graphite_flake_lot_totals": {
            "lot_cents": 238000,
            "bag_count": 600,
        },
        "test_cents_by_state": {"sampled": 54000},
    }
