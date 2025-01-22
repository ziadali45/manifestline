"""Outcome tests for the glass_ceramics_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_glass_ceramics_logistics import (
    glass_ceramics_logistics_by_product_family,
    glass_ceramics_logistics_crate_costs,
    glass_ceramics_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "glass_ceramic_consignment",
        "delivered>packed",
        {
            "reference": "GLC-530",
            "product_family": "ceramic_tile",
            "fragility": "fragile",
            "crate_count": 42,
            "freight_cents": 845000,
            "ship_on": "2027-08-23",
        },
    ),
    (
        "glass_ceramic_crate_pack",
        "shipped>packed",
        {
            "code": "GCP-26",
            "packing_kind": "timber_crate",
            "crate_count": 42,
            "pack_weight_grams": 38600000,
            "packing_cents": 214000,
            "packed_on": "2027-08-21",
        },
    ),
    (
        "glass_ceramic_breakage_inspection",
        "passed>inspected",
        {
            "code": "GBI-43",
            "pane_count": 180,
            "broken_count": 3,
            "breakage_bp": 167,
            "inspection_cents": 68000,
            "inspected_on": "2027-08-20",
        },
    ),
    (
        "glass_ceramic_kiln_batch",
        "graded>fired",
        {
            "code": "GKB-17",
            "kiln_name": "Kiln four roller hearth",
            "tile_count": 9600,
            "batch_weight_grams": 72100000,
            "firing_cents": 329000,
            "fired_on": "2027-08-19",
        },
    ),
    (
        "glass_ceramic_glazing_run",
        "passed>glazed",
        {
            "code": "GGR-52",
            "glaze_colour": "Sage matte",
            "piece_count": 2400,
            "glaze_grams": 486000,
            "glazing_cents": 156000,
            "glazed_on": "2027-08-18",
        },
    ),
    (
        "glass_ceramic_pane_cutting_order",
        "packed>cut",
        {
            "code": "GCO-35",
            "thickness_mm": 8,
            "pane_width_mm": 1500,
            "pane_count": 64,
            "cutting_cents": 92000,
            "cut_on": "2027-08-22",
        },
    ),
    (
        "glass_ceramic_sanitaryware_test",
        "passed>tested",
        {
            "code": "GST-61",
            "test_kind": "water_absorption",
            "sample_count": 6,
            "absorption_bp": 42,
            "test_cents": 54000,
            "tested_on": "2027-08-20",
        },
    ),
    (
        "glass_ceramic_showroom_delivery",
        "signed>routed",
        {
            "code": "GSD-48",
            "showroom_name": "Harbour tiles showroom",
            "piece_count": 320,
            "delivery_weight_grams": 9200000,
            "white_glove": True,
            "delivery_cents": 78000,
            "delivered_on": "2027-08-24",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
