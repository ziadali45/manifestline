"""Outcome tests for the ammonia_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ammonia_logistics import (
    ammonia_logistics_ammonia_refrigerated_lot_costs,
    ammonia_logistics_by_ammonia_kind,
    ammonia_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("ammonia_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_ammonia_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ammonia_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ammonia_consignment",
        {
            "reference": "AMM-714-R1",
            "ammonia_kind": "blue",
            "cargo_form": "refrigerated",
            "freight_cents": 1980000,
        },
        {
            "reference": "AMM-715-R2",
            "ammonia_kind": "green",
            "cargo_form": "refrigerated",
            "freight_cents": 1510000,
        },
    )
    child = seed(
        "ammonia_refrigerated_lot",
        ammonia_consignment=pid,
        code="ARL-21-R1",
        plant_name="Point Lisas ammonia plant",
        tank_count=6,
        lot_cents=573000,
    )
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "cooled")
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "loaded")
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "shipped")
    seed(
        "ammonia_purity_assay",
        ammonia_consignment=pid,
        code="APA-29-R1",
        test_cents=73000,
    )
    assert ammonia_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"nominated": 1, "cancelled": 1},
        "ammonia_refrigerated_lot_by_plant_name": {"Point Lisas ammonia plant": 1},
        "ammonia_purity_assay_by_state": {"sampled": 1},
    }
    assert ammonia_logistics_by_ammonia_kind(engine, ACTOR) == {
        "freight_cents_by_ammonia_kind": {"blue": 1980000},
        "freight_total_cents": 3490000,
        "freight_known": 2,
    }
    assert ammonia_logistics_ammonia_refrigerated_lot_costs(engine, ACTOR) == {
        "shipped_ammonia_refrigerated_lot_totals": {
            "lot_cents": 573000,
            "tank_count": 6,
        },
        "test_cents_by_state": {"sampled": 73000},
    }
