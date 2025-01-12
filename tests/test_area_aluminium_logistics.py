"""Outcome tests for the aluminium_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_aluminium_logistics import (
    aluminium_logistics_bundle_costs,
    aluminium_logistics_by_product_form,
    aluminium_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "aluminium_consignment",
        "delivered>loaded",
        {
            "reference": "ALU-720",
            "product_form": "coil",
            "alloy_series": "series_5000",
            "bundle_count": 24,
            "freight_cents": 2140000,
            "ship_on": "2027-08-16",
        },
    ),
    (
        "aluminium_ingot_bundle",
        "shipped>strapped",
        {
            "code": "AIB-41",
            "temper": "aged",
            "ingot_count": 36,
            "bundle_weight_grams": 918000000,
            "strap_count": 6,
            "bundle_cents": 486000,
            "packed_on": "2027-08-14",
        },
    ),
    (
        "aluminium_coil_inspection",
        "passed>inspected",
        {
            "code": "ACI-27",
            "gauge_mm": 3,
            "coil_width_mm": 1250,
            "defect_count": 2,
            "inspection_cents": 94000,
            "inspected_on": "2027-08-13",
        },
    ),
    (
        "aluminium_extrusion_pack",
        "delivered>packed",
        {
            "code": "AEP-58",
            "profile_name": "Curtain wall mullion",
            "profile_length_mm": 6000,
            "pack_count": 14,
            "pack_weight_grams": 28400000,
            "packing_cents": 173000,
            "packed_on": "2027-08-15",
        },
    ),
    (
        "aluminium_scrap_bale",
        "shipped>sorted",
        {
            "code": "ASB-19",
            "scrap_grade": "prompt",
            "bale_weight_grams": 640000000,
            "contamination_bp": 180,
            "bale_count": 9,
            "bale_cents": 221000,
            "baled_on": "2027-08-12",
        },
    ),
    (
        "aluminium_anodising_batch",
        "certified>anodised",
        {
            "code": "AAB-63",
            "finish": "bronze",
            "rack_count": 11,
            "batch_weight_grams": 9750000,
            "colour_fast": True,
            "anodising_cents": 148000,
            "treated_on": "2027-08-17",
        },
    ),
    (
        "aluminium_warehouse_receipt",
        "released>received",
        {
            "code": "AWR-34",
            "warehouse_name": "Northgate metals store",
            "pallet_count": 18,
            "stored_weight_grams": 412000000,
            "storage_cents": 87000,
            "received_on": "2027-08-18",
        },
    ),
    (
        "aluminium_mill_certificate",
        "certified>analysed",
        {
            "code": "AMC-72",
            "test_kind": "tensile",
            "sample_count": 5,
            "elongation_bp": 1420,
            "certificate_cents": 56000,
            "sampled_on": "2027-08-11",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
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
