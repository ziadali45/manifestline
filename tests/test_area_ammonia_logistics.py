"""Outcome tests for the ammonia_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_ammonia_logistics import (
    ammonia_logistics_ammonia_refrigerated_lot_costs,
    ammonia_logistics_by_ammonia_kind,
    ammonia_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "ammonia_consignment",
        "delivered>loaded",
        {
            "reference": "AMM-714",
            "ammonia_kind": "blue",
            "cargo_form": "refrigerated",
            "tank_count": 12,
            "freight_cents": 1980000,
            "ship_on": "2029-08-16",
        },
    ),
    (
        "ammonia_refrigerated_lot",
        "shipped>cooled",
        {
            "code": "ARL-21",
            "plant_name": "Point Lisas ammonia plant",
            "tank_count": 6,
            "lot_weight_grams": 30000000000,
            "lot_cents": 573000,
            "loaded_on": "2029-08-12",
        },
    ),
    (
        "ammonia_purity_assay",
        "retested>analysed",
        {
            "code": "APA-29",
            "purity_bp": 9980,
            "water_bp": 12,
            "sample_count": 14,
            "test_cents": 73000,
            "tested_on": "2029-08-09",
        },
    ),
    (
        "ammonia_synthesis_run",
        "failed>synthesising",
        {
            "code": "ASR-37",
            "plant_name": "Sluiskil synthesis plant",
            "feed_gas_grams": 44000000000,
            "ammonia_grams": 38000000000,
            "synthesis_cents": 694000,
            "run_on": "2029-08-20",
        },
    ),
    (
        "ammonia_hazard_declaration",
        "rejected>submitted",
        {
            "code": "AHD-45",
            "hazard_class": "toxic_gas",
            "shipment_count": 5,
            "declaration_cents": 52000,
            "declared_on": "2029-08-08",
        },
    ),
    (
        "ammonia_sphere_storage_receipt",
        "isolated>received",
        {
            "code": "ASSR-53",
            "terminal_name": "Wilhelmshaven ammonia terminal",
            "sphere_count": 8,
            "stored_grams": 24000000000,
            "storage_cents": 164000,
            "received_on": "2029-08-14",
        },
    ),
    (
        "ammonia_cracking_batch",
        "compressed>cracking",
        {
            "code": "ACB-61",
            "cracker_kind": "catalytic",
            "hydrogen_grade": "fuel_cell",
            "batch_count": 10,
            "hydrogen_grams": 5100000000,
            "cracking_cents": 381000,
            "cracked_on": "2029-08-23",
        },
    ),
    (
        "ammonia_tank_container_order",
        "despatched>purged",
        {
            "code": "ATCO-69",
            "container_count": 48,
            "filled_grams": 960000000,
            "filling_cents": 117000,
            "ordered_on": "2029-08-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_ammonia_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_ammonia_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "ammonia_consignment",
        {
            "reference": "AMM-714-R1",
            "ammonia_kind": "blue",
            "cargo_form": "refrigerated",
            "freight_cents": 1980000,
        },
        {
            "reference": "AMM-715-R2",
            "ammonia_kind": "green",
            "cargo_form": "refrigerated",
            "freight_cents": 1510000,
        },
    )
    child = seed(
        "ammonia_refrigerated_lot",
        ammonia_consignment=pid,
        code="ARL-21-R1",
        plant_name="Point Lisas ammonia plant",
        tank_count=6,
        lot_cents=573000,
    )
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "cooled")
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "loaded")
    engine.transition(ACTOR, "ammonia_refrigerated_lot", child["id"], "shipped")
    seed(
        "ammonia_purity_assay",
        ammonia_consignment=pid,
        code="APA-29-R1",
        test_cents=73000,
    )
    assert ammonia_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"nominated": 1, "cancelled": 1},
        "ammonia_refrigerated_lot_by_plant_name": {"Point Lisas ammonia plant": 1},
        "ammonia_purity_assay_by_state": {"sampled": 1},
    }
    assert ammonia_logistics_by_ammonia_kind(engine, ACTOR) == {
        "freight_cents_by_ammonia_kind": {"blue": 1980000},
        "freight_total_cents": 3490000,
        "freight_known": 2,
    }
    assert ammonia_logistics_ammonia_refrigerated_lot_costs(engine, ACTOR) == {
        "shipped_ammonia_refrigerated_lot_totals": {
            "lot_cents": 573000,
            "tank_count": 6,
        },
        "test_cents_by_state": {"sampled": 73000},
    }
