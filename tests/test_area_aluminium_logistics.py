"""Outcome tests for the aluminium_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_aluminium_logistics import (
    aluminium_logistics_bundle_costs,
    aluminium_logistics_by_product_form,
    aluminium_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("aluminium_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_aluminium_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_aluminium_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "aluminium_consignment",
        {
            "reference": "ALU-720-R1",
            "product_form": "coil",
            "alloy_series": "series_5000",
            "freight_cents": 2140000,
        },
        {
            "reference": "ALU-720-R2",
            "product_form": "ingot",
            "alloy_series": "series_5000",
            "freight_cents": 960000,
        },
    )
    child = seed(
        "aluminium_ingot_bundle",
        aluminium_consignment=pid,
        code="AIB-41-R1",
        temper="aged",
        ingot_count=36,
        bundle_cents=486000,
    )
    engine.transition(ACTOR, "aluminium_ingot_bundle", child["id"], "strapped")
    engine.transition(ACTOR, "aluminium_ingot_bundle", child["id"], "weighed")
    engine.transition(ACTOR, "aluminium_ingot_bundle", child["id"], "shipped")
    seed(
        "aluminium_coil_inspection",
        aluminium_consignment=pid,
        code="ACI-27-R1",
        inspection_cents=94000,
    )
    assert aluminium_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "aluminium_ingot_bundle_by_temper": {"aged": 1},
        "aluminium_coil_inspection_by_state": {"scheduled": 1},
    }
    assert aluminium_logistics_by_product_form(engine, ACTOR) == {
        "freight_cents_by_product_form": {"coil": 2140000},
        "freight_total_cents": 3100000,
        "freight_known": 2,
    }
    assert aluminium_logistics_bundle_costs(engine, ACTOR) == {
        "shipped_aluminium_ingot_bundle_totals": {
            "bundle_cents": 486000,
            "ingot_count": 36,
        },
        "inspection_cents_by_state": {"scheduled": 94000},
    }
