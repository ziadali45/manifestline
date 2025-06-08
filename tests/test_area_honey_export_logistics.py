"""Outcome tests for the honey_export_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_honey_export_logistics import (
    honey_export_logistics_by_honey_kind,
    honey_export_logistics_harvest_lot_costs,
    honey_export_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "honey_consignment",
        "delivered>packed",
        {
            "reference": "HNY-512",
            "honey_kind": "acacia",
            "format_kind": "bulk_drum",
            "drum_count": 120,
            "freight_cents": 1340000,
            "ship_on": "2029-05-17",
        },
    ),
    (
        "honey_harvest_lot",
        "settled>extracted",
        {
            "code": "HHL-19",
            "apiary_name": "River meadow apiary",
            "frame_count": 2400,
            "harvest_grams": 36000000,
            "lot_cents": 264000,
            "collected_on": "2029-04-22",
        },
    ),
    (
        "honey_moisture_assay",
        "retested>tested",
        {
            "code": "HMA-28",
            "moisture_bp": 1720,
            "heat_damage_bp": 90,
            "sample_count": 20,
            "assay_cents": 55000,
            "tested_on": "2029-04-29",
        },
    ),
    (
        "honey_drum_filling_run",
        "labelled>filling",
        {
            "code": "HDF-37",
            "drum_kind": "steel_drum",
            "drum_count": 120,
            "filled_grams": 36000000,
            "filling_cents": 91000,
            "filled_on": "2029-05-08",
        },
    ),
    (
        "honey_authenticity_certificate",
        "verified>submitted",
        {
            "code": "HAC-46",
            "test_kind": "pollen_analysis",
            "apiary_count": 14,
            "certificate_cents": 72000,
            "certified_on": "2029-05-02",
        },
    ),
    (
        "honey_warehouse_receipt",
        "released>received",
        {
            "code": "HWR-55",
            "warehouse_name": "Honey export warehouse",
            "pallet_count": 30,
            "stored_weight_grams": 38400000,
            "storage_cents": 76000,
            "received_on": "2029-05-10",
        },
    ),
    (
        "honey_decanting_order",
        "despatched>warmed",
        {
            "code": "HDO-64",
            "vessel_count": 8,
            "decanted_grams": 24000000,
            "decanting_cents": 63000,
            "ordered_on": "2029-05-12",
        },
    ),
    (
        "honey_jar_packing_lot",
        "shipped>filled",
        {
            "code": "HJP-73",
            "jar_format": "hex_jar",
            "jar_count": 14400,
            "packed_grams": 5040000,
            "packing_cents": 109000,
            "packed_on": "2029-05-14",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_honey_export_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_honey_export_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "honey_consignment",
        {
            "reference": "HNY-512-R1",
            "honey_kind": "acacia",
            "format_kind": "bulk_drum",
            "freight_cents": 1340000,
        },
        {
            "reference": "HNY-512-R2",
            "honey_kind": "wildflower",
            "format_kind": "bulk_drum",
            "freight_cents": 875000,
        },
    )
    child = seed(
        "honey_harvest_lot",
        honey_consignment=pid,
        code="HHL-19-R1",
        apiary_name="River meadow apiary",
        frame_count=2400,
        harvest_grams=36000000,
        lot_cents=264000,
    )
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "extracted")
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "strained")
    engine.transition(ACTOR, "honey_harvest_lot", child["id"], "settled")
    seed(
        "honey_moisture_assay",
        honey_consignment=pid,
        code="HMA-28-R1",
        assay_cents=55000,
    )
    assert honey_export_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "honey_harvest_lot_by_apiary_name": {"River meadow apiary": 1},
        "honey_moisture_assay_by_state": {"sampled": 1},
    }
    assert honey_export_logistics_by_honey_kind(engine, ACTOR) == {
        "freight_cents_by_honey_kind": {"acacia": 1340000},
        "freight_total_cents": 2215000,
        "freight_known": 2,
    }
    assert honey_export_logistics_harvest_lot_costs(engine, ACTOR) == {
        "settled_honey_harvest_lot_totals": {
            "lot_cents": 264000,
            "frame_count": 2400,
        },
        "assay_cents_by_state": {"sampled": 55000},
    }
