"""Outcome tests for the honey_export_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_honey_export_logistics import (
    honey_export_logistics_by_honey_kind,
    honey_export_logistics_harvest_lot_costs,
    honey_export_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("honey_export_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_honey_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_honey_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "honey_consignment",
        {
            "reference": "HNY-512-R1",
            "honey_kind": "acacia",
            "format_kind": "bulk_drum",
            "freight_cents": 1340000,
        },
        {
            "reference": "HNY-512-R2",
            "honey_kind": "wildflower",
            "format_kind": "bulk_drum",
            "freight_cents": 875000,
        },
    )
    child = seed(
        "honey_harvest_lot",
        honey_consignment=pid,
        code="HHL-19-R1",
        apiary_name="River meadow apiary",
        frame_count=2400,
        harvest_grams=36000000,
        lot_cents=264000,
    )
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "extracted")
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "strained")
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "settled")
    seed(
        "honey_moisture_assay",
        honey_consignment=pid,
        code="HMA-28-R1",
        assay_cents=55000,
    )
    assert honey_export_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "honey_harvest_lot_by_apiary_name": {"River meadow apiary": 1},
        "honey_moisture_assay_by_state": {"sampled": 1},
    }
    assert honey_export_logistics_by_honey_kind(engine, ACTOR) == {
        "freight_cents_by_honey_kind": {"acacia": 1340000},
        "freight_total_cents": 2215000,
        "freight_known": 2,
    }
    assert honey_export_logistics_harvest_lot_costs(engine, ACTOR) == {
        "settled_honey_harvest_lot_totals": {
            "lot_cents": 264000,
            "frame_count": 2400,
        },
        "assay_cents_by_state": {"sampled": 55000},
    }
