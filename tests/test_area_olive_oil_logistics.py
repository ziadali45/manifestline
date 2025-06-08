"""Outcome tests for the olive_oil_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_olive_oil_logistics import (
    olive_oil_logistics_by_oil_grade,
    olive_oil_logistics_pipeline,
    olive_oil_logistics_pressing_batch_costs,
)

BEHAVIOUR_CASES = (
    (
        "olive_oil_consignment",
        "delivered>bottled",
        {
            "reference": "OLV-426",
            "oil_grade": "extra_virgin",
            "harvest_kind": "early",
            "bottle_count": 12000,
            "freight_cents": 1560000,
            "ship_on": "2028-12-14",
        },
    ),
    (
        "olive_pressing_batch",
        "settled>crushed",
        {
            "code": "OPB-16",
            "mill_name": "Hillside olive mill",
            "olive_grams": 240000000,
            "oil_grams": 36000000,
            "pressing_cents": 286000,
            "pressed_on": "2028-11-20",
        },
    ),
    (
        "olive_oil_acidity_assay",
        "retested>tested",
        {
            "code": "OAA-25",
            "free_acidity_bp": 42,
            "oxidation_bp": 180,
            "sample_count": 18,
            "assay_cents": 64000,
            "tested_on": "2028-11-27",
        },
    ),
    (
        "olive_oil_tank_storage",
        "drawn>filled",
        {
            "code": "OTS-34",
            "tank_name": "Stainless tank hall",
            "tank_count": 6,
            "stored_grams": 36000000,
            "storage_cents": 97000,
            "filled_on": "2028-11-29",
        },
    ),
    (
        "olive_oil_bottling_run",
        "labelled>filling",
        {
            "code": "OBR-43",
            "bottle_format": "glass_bottle",
            "bottle_count": 12000,
            "filled_grams": 9000000,
            "bottling_cents": 175000,
            "bottled_on": "2028-12-08",
        },
    ),
    (
        "olive_oil_origin_certificate",
        "verified>submitted",
        {
            "code": "OOC-52",
            "certification_kind": "protected_origin",
            "appellation_name": "Northern grove appellation",
            "grove_count": 31,
            "certificate_cents": 48000,
            "certified_on": "2028-12-02",
        },
    ),
    (
        "olive_oil_blending_order",
        "approved>blended",
        {
            "code": "OBO-61",
            "blend_kind": "single_estate",
            "component_count": 3,
            "blended_grams": 18000000,
            "blending_cents": 69000,
            "blended_on": "2028-12-04",
        },
    ),
    (
        "olive_oil_export_case_lot",
        "shipped>packed",
        {
            "code": "OEC-70",
            "case_format": "cardboard_case",
            "case_count": 1000,
            "packed_grams": 10800000,
            "packing_cents": 83000,
            "packed_on": "2028-12-10",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_olive_oil_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_olive_oil_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "olive_oil_consignment",
        {
            "reference": "OLV-426-R1",
            "oil_grade": "extra_virgin",
            "harvest_kind": "early",
            "freight_cents": 1560000,
        },
        {
            "reference": "OLV-426-R2",
            "oil_grade": "virgin",
            "harvest_kind": "late",
            "freight_cents": 980000,
        },
    )
    child = seed(
        "olive_pressing_batch",
        olive_oil_consignment=pid,
        code="OPB-16-R1",
        mill_name="Hillside olive mill",
        oil_grams=36000000,
        pressing_cents=286000,
    )
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "crushed")
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "pressed")
    engine.transition(ACTOR, "olive_pressing_batch", child["id"], "settled")
    seed(
        "olive_oil_acidity_assay",
        olive_oil_consignment=pid,
        code="OAA-25-R1",
        assay_cents=64000,
    )
    assert olive_oil_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "olive_pressing_batch_by_mill_name": {"Hillside olive mill": 1},
        "olive_oil_acidity_assay_by_state": {"sampled": 1},
    }
    assert olive_oil_logistics_by_oil_grade(engine, ACTOR) == {
        "freight_cents_by_oil_grade": {"extra_virgin": 1560000},
        "freight_total_cents": 2540000,
        "freight_known": 2,
    }
    assert olive_oil_logistics_pressing_batch_costs(engine, ACTOR) == {
        "settled_olive_pressing_batch_totals": {
            "pressing_cents": 286000,
            "oil_grams": 36000000,
        },
        "assay_cents_by_state": {"sampled": 64000},
    }
