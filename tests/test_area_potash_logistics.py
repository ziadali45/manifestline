"""Outcome tests for the potash_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_potash_logistics import (
    potash_logistics_by_potash_kind,
    potash_logistics_pipeline,
    potash_logistics_potash_granular_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "potash_consignment",
        "delivered>bagged",
        {
            "reference": "POT-603",
            "potash_kind": "mop",
            "grade_class": "granular",
            "bag_count": 2400,
            "freight_cents": 1190000,
            "ship_on": "2028-09-21",
        },
    ),
    (
        "potash_granular_lot",
        "shipped>screened",
        {
            "code": "PGL-19",
            "mine_name": "Esterhazy potash mine",
            "wagon_count": 110,
            "lot_weight_grams": 11000000000,
            "lot_cents": 391000,
            "loaded_on": "2028-09-17",
        },
    ),
    (
        "potash_k2o_assay",
        "retested>assayed",
        {
            "code": "PKA-27",
            "k2o_bp": 6050,
            "chloride_bp": 4620,
            "sample_count": 26,
            "test_cents": 47000,
            "tested_on": "2028-09-14",
        },
    ),
    (
        "potash_flotation_run",
        "failed>conditioning",
        {
            "code": "PFR-35",
            "plant_name": "Bethune flotation plant",
            "feed_grams": 54000000000,
            "concentrate_grams": 19000000000,
            "flotation_cents": 318000,
            "run_on": "2028-09-24",
        },
    ),
    (
        "potash_origin_declaration",
        "rejected>declared",
        {
            "code": "POD-43",
            "origin_kind": "solution_mined",
            "lot_count": 9,
            "declaration_cents": 24000,
            "declared_on": "2028-09-15",
        },
    ),
    (
        "potash_warehouse_receipt",
        "caked>received",
        {
            "code": "PWR-51",
            "warehouse_name": "Vancouver potash warehouse",
            "bay_count": 18,
            "stored_weight_grams": 36000000000,
            "storage_cents": 141000,
            "received_on": "2028-09-19",
        },
    ),
    (
        "potash_fertilizer_blend_batch",
        "bagged>blended",
        {
            "code": "PFBB-59",
            "blend_kind": "npk",
            "coating_kind": "anti_caking",
            "batch_count": 15,
            "blend_grams": 15000000000,
            "blending_cents": 276000,
            "blended_on": "2028-09-27",
        },
    ),
    (
        "potash_rail_wagon_order",
        "despatched>spotted",
        {
            "code": "PRWO-67",
            "wagon_count": 110,
            "loaded_grams": 11000000000,
            "wagon_cents": 132000,
            "ordered_on": "2028-09-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_potash_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_potash_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "potash_consignment",
        {
            "reference": "POT-603-R1",
            "potash_kind": "mop",
            "grade_class": "granular",
            "freight_cents": 1190000,
        },
        {
            "reference": "POT-604-R2",
            "potash_kind": "sop",
            "grade_class": "granular",
            "freight_cents": 880000,
        },
    )
    child = seed(
        "potash_granular_lot",
        potash_consignment=pid,
        code="PGL-19-R1",
        mine_name="Esterhazy potash mine",
        wagon_count=110,
        lot_cents=391000,
    )
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "screened")
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "loaded")
    engine.transition(ACTOR, "potash_granular_lot", child["id"], "shipped")
    seed(
        "potash_k2o_assay",
        potash_consignment=pid,
        code="PKA-27-R1",
        test_cents=47000,
    )
    assert potash_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "potash_granular_lot_by_mine_name": {"Esterhazy potash mine": 1},
        "potash_k2o_assay_by_state": {"sampled": 1},
    }
    assert potash_logistics_by_potash_kind(engine, ACTOR) == {
        "freight_cents_by_potash_kind": {"mop": 1190000},
        "freight_total_cents": 2070000,
        "freight_known": 2,
    }
    assert potash_logistics_potash_granular_lot_costs(engine, ACTOR) == {
        "shipped_potash_granular_lot_totals": {
            "lot_cents": 391000,
            "wagon_count": 110,
        },
        "test_cents_by_state": {"sampled": 47000},
    }
