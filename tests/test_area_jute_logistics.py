"""Outcome tests for the jute_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_jute_logistics import (
    jute_logistics_by_fibre_kind,
    jute_logistics_fibre_lot_costs,
    jute_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "jute_consignment",
        "delivered>baled",
        {
            "reference": "JUT-704",
            "fibre_kind": "tossa",
            "product_kind": "hessian",
            "bale_count": 720,
            "freight_cents": 1025000,
            "ship_on": "2029-09-19",
        },
    ),
    (
        "jute_fibre_lot",
        "spun>graded",
        {
            "code": "JFL-17",
            "supplier_name": "Delta jute supplier",
            "bale_count": 720,
            "fibre_grams": 129600000,
            "lot_cents": 219000,
            "received_on": "2029-08-21",
        },
    ),
    (
        "jute_retting_batch",
        "dried>submerged",
        {
            "code": "JRB-26",
            "pond_name": "Retting pond north",
            "bundle_count": 3600,
            "retted_grams": 144000000,
            "retting_cents": 88000,
            "retted_on": "2029-08-14",
        },
    ),
    (
        "jute_moisture_assay",
        "retested>tested",
        {
            "code": "JMA-35",
            "moisture_bp": 1180,
            "trash_bp": 240,
            "sample_count": 28,
            "assay_cents": 47000,
            "tested_on": "2029-08-28",
        },
    ),
    (
        "jute_weaving_run",
        "rolled>weaving",
        {
            "code": "JWR-44",
            "weave_kind": "plain",
            "loom_count": 24,
            "woven_grams": 86400000,
            "weaving_cents": 176000,
            "woven_on": "2029-09-04",
        },
    ),
    (
        "jute_export_declaration",
        "verified>declared",
        {
            "code": "JED-53",
            "declaration_kind": "fibre_content",
            "farm_count": 64,
            "declaration_cents": 33000,
            "declared_on": "2029-09-08",
        },
    ),
    (
        "jute_warehouse_receipt",
        "released>received",
        {
            "code": "JUW-62",
            "warehouse_name": "Jute bale warehouse",
            "bale_count": 720,
            "stored_weight_grams": 129600000,
            "storage_cents": 92000,
            "received_on": "2029-09-11",
        },
    ),
    (
        "jute_baling_order",
        "despatched>pressed",
        {
            "code": "JBO-71",
            "bale_count": 720,
            "baled_grams": 129600000,
            "baling_cents": 105000,
            "ordered_on": "2029-09-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_jute_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_jute_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "jute_consignment",
        {
            "reference": "JUT-704-R1",
            "fibre_kind": "tossa",
            "product_kind": "hessian",
            "freight_cents": 1025000,
        },
        {
            "reference": "JUT-704-R2",
            "fibre_kind": "white",
            "product_kind": "hessian",
            "freight_cents": 690000,
        },
    )
    child = seed(
        "jute_fibre_lot",
        jute_consignment=pid,
        code="JFL-17-R1",
        supplier_name="Delta jute supplier",
        bale_count=720,
        fibre_grams=129600000,
        lot_cents=219000,
    )
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "graded")
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "softened")
    engine.transition(ACTOR, "jute_fibre_lot", child["id"], "spun")
    seed(
        "jute_moisture_assay",
        jute_consignment=pid,
        code="JMA-35-R1",
        assay_cents=47000,
    )
    assert jute_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "jute_fibre_lot_by_supplier_name": {"Delta jute supplier": 1},
        "jute_moisture_assay_by_state": {"sampled": 1},
    }
    assert jute_logistics_by_fibre_kind(engine, ACTOR) == {
        "freight_cents_by_fibre_kind": {"tossa": 1025000},
        "freight_total_cents": 1715000,
        "freight_known": 2,
    }
    assert jute_logistics_fibre_lot_costs(engine, ACTOR) == {
        "spun_jute_fibre_lot_totals": {
            "lot_cents": 219000,
            "bale_count": 720,
        },
        "assay_cents_by_state": {"sampled": 47000},
    }
