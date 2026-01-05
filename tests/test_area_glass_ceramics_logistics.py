"""Outcome tests for the glass_ceramics_logistics catalogue area."""

from conftest import ACTOR, area_cases, guide_behaviour_cases, seed_pair
from manifestline.engine import Engine
from manifestline.reports_glass_ceramics_logistics import (
    glass_ceramics_logistics_by_product_family,
    glass_ceramics_logistics_crate_costs,
    glass_ceramics_logistics_pipeline,
)

BEHAVIOUR_CASES = guide_behaviour_cases("glass_ceramics_logistics")


@area_cases(BEHAVIOUR_CASES)
def test_glass_ceramics_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_glass_ceramics_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "glass_ceramic_consignment",
        {
            "reference": "GLC-530-R1",
            "product_family": "ceramic_tile",
            "fragility": "fragile",
            "freight_cents": 845000,
        },
        {
            "reference": "GLC-530-R2",
            "product_family": "float_glass",
            "fragility": "fragile",
            "freight_cents": 1190000,
        },
    )
    child = seed(
        "glass_ceramic_crate_pack",
        glass_ceramic_consignment=pid,
        code="GCP-26-R1",
        packing_kind="timber_crate",
        crate_count=42,
        packing_cents=214000,
    )
    engine.transition(ACTOR, "glass_ceramic_crate_pack", child["id"], "packed")
    engine.transition(ACTOR, "glass_ceramic_crate_pack", child["id"], "sealed")
    engine.transition(ACTOR, "glass_ceramic_crate_pack", child["id"], "shipped")
    seed(
        "glass_ceramic_breakage_inspection",
        glass_ceramic_consignment=pid,
        code="GBI-43-R1",
        inspection_cents=68000,
    )
    assert glass_ceramics_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "glass_ceramic_crate_pack_by_packing_kind": {"timber_crate": 1},
        "glass_ceramic_breakage_inspection_by_state": {"scheduled": 1},
    }
    assert glass_ceramics_logistics_by_product_family(engine, ACTOR) == {
        "freight_cents_by_product_family": {"ceramic_tile": 845000},
        "freight_total_cents": 2035000,
        "freight_known": 2,
    }
    assert glass_ceramics_logistics_crate_costs(engine, ACTOR) == {
        "shipped_glass_ceramic_crate_pack_totals": {
            "packing_cents": 214000,
            "crate_count": 42,
        },
        "inspection_cents_by_state": {"scheduled": 68000},
    }
