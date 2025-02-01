"""Outcome tests for the granite_marble_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_granite_marble_logistics import (
    granite_marble_logistics_by_stone_kind,
    granite_marble_logistics_crate_costs,
    granite_marble_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "stone_consignment",
        "delivered>loaded",
        {
            "reference": "STN-418",
            "stone_kind": "granite",
            "product_form": "slab",
            "crate_count": 46,
            "freight_cents": 2130000,
            "ship_on": "2028-05-08",
        },
    ),
    (
        "stone_slab_crate",
        "shipped>polished",
        {
            "code": "SSC-19",
            "finish": "polished",
            "slab_count": 12,
            "crate_weight_grams": 864000000,
            "crating_cents": 187000,
            "crated_on": "2028-05-05",
        },
    ),
    (
        "stone_block_quarry_lot",
        "shipped>squared",
        {
            "code": "SBQL-28",
            "quarry_name": "Highland granite quarry",
            "block_count": 18,
            "lot_weight_grams": 4860000000,
            "lot_cents": 412000,
            "extracted_on": "2028-04-24",
        },
    ),
    (
        "stone_slab_inspection",
        "repaired>inspected",
        {
            "code": "SSI-37",
            "slab_length_mm": 3200,
            "slab_width_mm": 1900,
            "crack_count": 1,
            "inspection_cents": 54000,
            "inspected_on": "2028-05-04",
        },
    ),
    (
        "stone_gang_saw_run",
        "failed>sawing",
        {
            "code": "SGSR-46",
            "saw_name": "Gang saw line two",
            "slab_count": 84,
            "blade_count": 62,
            "sawing_cents": 236000,
            "run_on": "2028-04-29",
        },
    ),
    (
        "stone_resin_treatment_batch",
        "failed>treated",
        {
            "code": "SRTB-55",
            "resin_kind": "epoxy",
            "slab_count": 36,
            "treatment_cents": 92000,
            "treated_on": "2028-05-02",
        },
    ),
    (
        "stone_aframe_transport_order",
        "delivered>loaded",
        {
            "code": "SATO-64",
            "carrier_name": "Heavy stone haulage",
            "aframe_count": 9,
            "load_weight_grams": 2160000000,
            "transport_cents": 318000,
            "loaded_on": "2028-05-07",
        },
    ),
    (
        "stone_warehouse_receipt",
        "chipped>received",
        {
            "code": "SWR-73",
            "warehouse_name": "Stone yard warehouse",
            "crate_count": 46,
            "stored_weight_grams": 3312000000,
            "storage_cents": 126000,
            "received_on": "2028-05-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_granite_marble_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_granite_marble_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "stone_consignment",
        {
            "reference": "STN-418-R1",
            "stone_kind": "granite",
            "product_form": "slab",
            "freight_cents": 2130000,
        },
        {
            "reference": "STN-418-R2",
            "stone_kind": "marble",
            "product_form": "slab",
            "freight_cents": 1490000,
        },
    )
    child = seed(
        "stone_slab_crate",
        stone_consignment=pid,
        code="SSC-19-R1",
        finish="polished",
        slab_count=12,
        crating_cents=187000,
    )
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "polished")
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "crated")
    engine.transition(ACTOR, "stone_slab_crate", child["id"], "shipped")
    seed(
        "stone_slab_inspection",
        stone_consignment=pid,
        code="SSI-37-R1",
        inspection_cents=54000,
    )
    assert granite_marble_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "stone_slab_crate_by_finish": {"polished": 1},
        "stone_slab_inspection_by_state": {"scheduled": 1},
    }
    assert granite_marble_logistics_by_stone_kind(engine, ACTOR) == {
        "freight_cents_by_stone_kind": {"granite": 2130000},
        "freight_total_cents": 3620000,
        "freight_known": 2,
    }
    assert granite_marble_logistics_crate_costs(engine, ACTOR) == {
        "shipped_stone_slab_crate_totals": {
            "crating_cents": 187000,
            "slab_count": 12,
        },
        "inspection_cents_by_state": {"scheduled": 54000},
    }
