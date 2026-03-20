"""Outcome tests for the lithium_brine_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_lithium_brine_logistics import (
    lithium_brine_logistics_by_brine_kind,
    lithium_brine_logistics_lithium_carbonate_lot_costs,
    lithium_brine_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("lithium_brine_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_lithium_brine_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_lithium_brine_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lithium_brine_consignment",
        {
            "reference": "LIB-241-R1",
            "brine_kind": "salar",
            "product_form": "carbonate",
            "freight_cents": 1485000,
        },
        {
            "reference": "LIB-242-R2",
            "brine_kind": "geothermal",
            "product_form": "carbonate",
            "freight_cents": 975000,
        },
    )
    child = seed(
        "lithium_carbonate_lot",
        lithium_brine_consignment=pid,
        code="LCL-11-R1",
        plant_name="Salar carbonate plant",
        bag_count=640,
        lot_cents=312000,
    )
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "palletised")
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "loaded")
    engine.transition(ACTOR, "lithium_carbonate_lot", child["id"], "shipped")
    seed(
        "lithium_brine_assay_certificate",
        lithium_brine_consignment=pid,
        code="LBAC-19-R1",
        test_cents=88000,
    )
    assert lithium_brine_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"nominated": 1, "cancelled": 1},
        "lithium_carbonate_lot_by_plant_name": {"Salar carbonate plant": 1},
        "lithium_brine_assay_certificate_by_state": {"sampled": 1},
    }
    assert lithium_brine_logistics_by_brine_kind(engine, ACTOR) == {
        "freight_cents_by_brine_kind": {"salar": 1485000},
        "freight_total_cents": 2460000,
        "freight_known": 2,
    }
    assert lithium_brine_logistics_lithium_carbonate_lot_costs(engine, ACTOR) == {
        "shipped_lithium_carbonate_lot_totals": {
            "lot_cents": 312000,
            "bag_count": 640,
        },
        "test_cents_by_state": {"sampled": 88000},
    }
