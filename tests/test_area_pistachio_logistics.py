"""Outcome tests for the pistachio_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_pistachio_logistics import (
    pistachio_logistics_by_variety_kind,
    pistachio_logistics_harvest_lot_costs,
    pistachio_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "pistachio_consignment",
        "delivered>packed",
        {
            "reference": "PST-318",
            "variety_kind": "kerman",
            "format_kind": "roasted_salted",
            "pack_count": 9600,
            "freight_cents": 1730000,
            "ship_on": "2029-02-11",
        },
    ),
    (
        "pistachio_harvest_lot",
        "sorted>hulled",
        {
            "code": "PHL-18",
            "orchard_name": "Kerman pistachio orchard",
            "bin_count": 180,
            "harvest_grams": 144000000,
            "lot_cents": 428000,
            "picked_on": "2029-01-24",
        },
    ),
    (
        "pistachio_aflatoxin_assay",
        "retested>tested",
        {
            "code": "PAA-27",
            "moisture_bp": 640,
            "contamination_bp": 35,
            "sample_count": 30,
            "assay_cents": 92000,
            "tested_on": "2029-01-30",
        },
    ),
    (
        "pistachio_roasting_batch",
        "packed>roasting",
        {
            "code": "PRB-36",
            "roast_kind": "dry_roast",
            "salt_kind": "salted",
            "batch_grams": 48000000,
            "roasting_cents": 164000,
            "roasted_on": "2029-02-03",
        },
    ),
    (
        "pistachio_kernel_sorting_run",
        "packed>sorting",
        {
            "code": "PKS-45",
            "sorter_name": "Optical kernel sorter",
            "kernel_grams": 36000000,
            "shell_grams": 9000000,
            "sorting_cents": 118000,
            "sorted_on": "2029-02-01",
        },
    ),
    (
        "pistachio_export_declaration",
        "verified>declared",
        {
            "code": "PED-54",
            "declaration_kind": "aflatoxin_screened",
            "orchard_count": 22,
            "declaration_cents": 41000,
            "declared_on": "2029-02-05",
        },
    ),
    (
        "pistachio_cold_store_receipt",
        "released>received",
        {
            "code": "PCS-63",
            "store_name": "Pistachio cold store",
            "pallet_count": 48,
            "stored_weight_grams": 57600000,
            "storage_cents": 103000,
            "received_on": "2029-02-07",
        },
    ),
    (
        "pistachio_retail_packing_order",
        "despatched>filled",
        {
            "code": "PRP-72",
            "pack_format": "pouch",
            "pack_count": 9600,
            "packed_grams": 48000000,
            "packing_cents": 142000,
            "ordered_on": "2029-02-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_pistachio_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_pistachio_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "pistachio_consignment",
        {
            "reference": "PST-318-R1",
            "variety_kind": "kerman",
            "format_kind": "roasted_salted",
            "freight_cents": 1730000,
        },
        {
            "reference": "PST-318-R2",
            "variety_kind": "akbari",
            "format_kind": "kernel",
            "freight_cents": 1215000,
        },
    )
    child = seed(
        "pistachio_harvest_lot",
        pistachio_consignment=pid,
        code="PHL-18-R1",
        orchard_name="Kerman pistachio orchard",
        bin_count=180,
        harvest_grams=144000000,
        lot_cents=428000,
    )
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "hulled")
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "dried")
    engine.transition(ACTOR, "pistachio_harvest_lot", child["id"], "sorted")
    seed(
        "pistachio_aflatoxin_assay",
        pistachio_consignment=pid,
        code="PAA-27-R1",
        assay_cents=92000,
    )
    assert pistachio_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "pistachio_harvest_lot_by_orchard_name": {"Kerman pistachio orchard": 1},
        "pistachio_aflatoxin_assay_by_state": {"sampled": 1},
    }
    assert pistachio_logistics_by_variety_kind(engine, ACTOR) == {
        "freight_cents_by_variety_kind": {"kerman": 1730000},
        "freight_total_cents": 2945000,
        "freight_known": 2,
    }
    assert pistachio_logistics_harvest_lot_costs(engine, ACTOR) == {
        "sorted_pistachio_harvest_lot_totals": {
            "lot_cents": 428000,
            "bin_count": 180,
        },
        "assay_cents_by_state": {"sampled": 92000},
    }
