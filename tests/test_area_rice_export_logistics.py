"""Outcome tests for the rice_export_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_rice_export_logistics import (
    rice_export_logistics_by_rice_kind,
    rice_export_logistics_lot_costs,
    rice_export_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "rice_export_shipment",
        "delivered>milled",
        {
            "reference": "RCE-641",
            "rice_kind": "basmati",
            "grade_class": "premium",
            "bag_count": 12500,
            "freight_cents": 1172500,
            "ship_on": "2028-12-16",
        },
    ),
    (
        "rice_milling_lot",
        "bagged>milled",
        {
            "code": "RCML-19",
            "mill_name": "Punjab rice mill",
            "bag_count": 6250,
            "lot_weight_grams": 312500000,
            "milling_cents": 342000,
            "milled_on": "2028-12-09",
        },
    ),
    (
        "rice_quality_certificate",
        "passed>tested",
        {
            "code": "RCQC-28",
            "broken_bp": 420,
            "moisture_bp": 1310,
            "chalky_bp": 160,
            "sample_count": 22,
            "test_cents": 58000,
            "tested_on": "2028-12-10",
        },
    ),
    (
        "rice_warehouse_receipt",
        "released>received",
        {
            "code": "RCWR-37",
            "warehouse_name": "Kandla bagged warehouse",
            "bag_count": 12500,
            "stored_grams": 625000000,
            "storage_cents": 119000,
            "received_on": "2028-12-12",
        },
    ),
    (
        "rice_origin_declaration",
        "verified>declared",
        {
            "code": "RCOD-46",
            "origin_kind": "single_origin",
            "farm_count": 86,
            "declaration_cents": 34000,
            "declared_on": "2028-12-08",
        },
    ),
    (
        "rice_parboiling_run",
        "dried>soaking",
        {
            "code": "RCPR-55",
            "plant_name": "Parboiling plant two",
            "batch_count": 9,
            "parboiled_grams": 450000000,
            "parboiling_cents": 207000,
            "run_on": "2028-12-11",
        },
    ),
    (
        "rice_container_stuffing_order",
        "despatched>stuffing",
        {
            "code": "RCCO-64",
            "depot_name": "Mundra container depot",
            "container_count": 25,
            "stuffed_grams": 625000000,
            "stuffing_cents": 238000,
            "ordered_on": "2028-12-13",
        },
    ),
    (
        "rice_fortification_batch",
        "approved>fortified",
        {
            "code": "RCFB-73",
            "nutrient_kind": "multi_nutrient",
            "dosage_bp": 95,
            "batch_count": 12,
            "fortification_cents": 87000,
            "produced_on": "2028-12-07",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_rice_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_rice_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "rice_export_shipment",
        {
            "reference": "RCE-641-R1",
            "rice_kind": "basmati",
            "grade_class": "premium",
            "freight_cents": 1172500,
        },
        {
            "reference": "RCE-641-R2",
            "rice_kind": "jasmine",
            "grade_class": "premium",
            "freight_cents": 849000,
        },
    )
    child = seed(
        "rice_milling_lot",
        rice_export_shipment=pid,
        code="RCML-19-R1",
        mill_name="Punjab rice mill",
        bag_count=6250,
        milling_cents=342000,
    )
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "milled")
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "polished")
    engine.transition(ACTOR, "rice_milling_lot", child["id"], "bagged")
    seed(
        "rice_quality_certificate",
        rice_export_shipment=pid,
        code="RCQC-28-R1",
        test_cents=58000,
    )
    assert rice_export_logistics_pipeline(engine, ACTOR) == {
        "shipments_by_state": {
            "contracted": 1,
            "cancelled": 1,
        },
        "lots_by_mill_name": {
            "Punjab rice mill": 1,
        },
        "assays_by_state": {
            "sampled": 1,
        },
    }
    assert rice_export_logistics_by_rice_kind(engine, ACTOR) == {
        "by_rice_kind": {
            "basmati": 1172500,
        },
        "freight_total_cents": 2021500,
        "freight_known": 2,
    }
    assert rice_export_logistics_lot_costs(engine, ACTOR) == {
        "lot_totals": {
            "milling_cents": 342000,
            "bag_count": 6250,
        },
        "assay_cents_by_state": {
            "sampled": 58000,
        },
    }
