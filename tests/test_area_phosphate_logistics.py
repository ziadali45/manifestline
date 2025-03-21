"""Outcome tests for the phosphate_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_phosphate_logistics import (
    phosphate_logistics_by_phosphate_kind,
    phosphate_logistics_phosphate_rock_lot_costs,
    phosphate_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "phosphate_consignment",
        "delivered>loaded",
        {
            "reference": "PHO-512",
            "phosphate_kind": "rock",
            "grade_class": "premium",
            "parcel_count": 14,
            "freight_cents": 1740000,
            "ship_on": "2029-05-07",
        },
    ),
    (
        "phosphate_rock_lot",
        "shipped>crushed",
        {
            "code": "PRL-17",
            "mine_name": "Khouribga phosphate mine",
            "parcel_count": 7,
            "lot_weight_grams": 42000000000,
            "lot_cents": 664000,
            "loaded_on": "2029-05-03",
        },
    ),
    (
        "phosphate_p2o5_assay",
        "retested>assayed",
        {
            "code": "PPA-25",
            "p2o5_bp": 3250,
            "moisture_bp": 180,
            "sample_count": 40,
            "test_cents": 61000,
            "tested_on": "2029-04-28",
        },
    ),
    (
        "phosphate_beneficiation_run",
        "failed>washing",
        {
            "code": "PBR-33",
            "plant_name": "Jorf Lasfar beneficiation plant",
            "feed_grams": 90000000000,
            "concentrate_grams": 58000000000,
            "beneficiation_cents": 402000,
            "run_on": "2029-05-10",
        },
    ),
    (
        "phosphate_cadmium_declaration",
        "rejected>declared",
        {
            "code": "PCD-41",
            "cadmium_class": "low",
            "lot_count": 14,
            "declaration_cents": 29000,
            "declared_on": "2029-04-30",
        },
    ),
    (
        "phosphate_silo_storage_receipt",
        "contaminated>received",
        {
            "code": "PSSR-49",
            "silo_name": "Safi phosphate silo",
            "cell_count": 22,
            "stored_grams": 66000000000,
            "storage_cents": 189000,
            "received_on": "2029-05-05",
        },
    ),
    (
        "phosphate_fertilizer_blending_batch",
        "bagged>blended",
        {
            "code": "PFBB-57",
            "blend_kind": "dap",
            "nutrient_class": "high",
            "batch_count": 16,
            "blend_grams": 32000000000,
            "blending_cents": 448000,
            "blended_on": "2029-05-14",
        },
    ),
    (
        "phosphate_bulk_vessel_loading_order",
        "sailed>loading",
        {
            "code": "PBVLO-65",
            "hold_count": 7,
            "loaded_grams": 84000000000,
            "loading_cents": 226000,
            "ordered_on": "2029-05-06",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_phosphate_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_phosphate_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "phosphate_consignment",
        {
            "reference": "PHO-512-R1",
            "phosphate_kind": "rock",
            "grade_class": "premium",
            "freight_cents": 1740000,
        },
        {
            "reference": "PHO-513-R2",
            "phosphate_kind": "dap",
            "grade_class": "premium",
            "freight_cents": 1290000,
        },
    )
    child = seed(
        "phosphate_rock_lot",
        phosphate_consignment=pid,
        code="PRL-17-R1",
        mine_name="Khouribga phosphate mine",
        parcel_count=7,
        lot_cents=664000,
    )
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "crushed")
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "loaded")
    engine.transition(ACTOR, "phosphate_rock_lot", child["id"], "shipped")
    seed(
        "phosphate_p2o5_assay",
        phosphate_consignment=pid,
        code="PPA-25-R1",
        test_cents=61000,
    )
    assert phosphate_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "phosphate_rock_lot_by_mine_name": {"Khouribga phosphate mine": 1},
        "phosphate_p2o5_assay_by_state": {"sampled": 1},
    }
    assert phosphate_logistics_by_phosphate_kind(engine, ACTOR) == {
        "freight_cents_by_phosphate_kind": {"rock": 1740000},
        "freight_total_cents": 3030000,
        "freight_known": 2,
    }
    assert phosphate_logistics_phosphate_rock_lot_costs(engine, ACTOR) == {
        "shipped_phosphate_rock_lot_totals": {
            "lot_cents": 664000,
            "parcel_count": 7,
        },
        "test_cents_by_state": {"sampled": 61000},
    }
