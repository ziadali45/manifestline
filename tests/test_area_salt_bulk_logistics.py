"""Outcome tests for the salt_bulk_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_salt_bulk_logistics import (
    salt_bulk_logistics_by_salt_kind,
    salt_bulk_logistics_pipeline,
    salt_bulk_logistics_stockpile_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "salt_bulk_consignment",
        "delivered>stockpiled",
        {
            "reference": "SLT-619",
            "salt_kind": "solar_salt",
            "grade_kind": "chlor_alkali",
            "hold_count": 5,
            "freight_cents": 1935000,
            "ship_on": "2028-06-22",
        },
    ),
    (
        "salt_stockpile_lot",
        "loaded>washed",
        {
            "code": "SSPL-18",
            "salt_pan_name": "Kestrel salt pans",
            "pile_count": 7,
            "lot_weight_grams": 28500000000,
            "lot_cents": 428000,
            "harvested_on": "2028-06-15",
        },
    ),
    (
        "salt_purity_assay",
        "passed>tested",
        {
            "code": "SPA-29",
            "sodium_chloride_bp": 9860,
            "moisture_bp": 210,
            "sample_count": 24,
            "assay_cents": 47600,
            "tested_on": "2028-06-16",
        },
    ),
    (
        "salt_washing_run",
        "dried>washing",
        {
            "code": "SWR-30",
            "brine_grams": 3200000000,
            "washed_grams": 27100000000,
            "washing_cents": 264000,
            "run_on": "2028-06-18",
        },
    ),
    (
        "salt_iodisation_batch",
        "bagged>dosing",
        {
            "code": "SIB-41",
            "dosage_bp": 32,
            "bag_count": 6400,
            "batch_grams": 320000000,
            "iodisation_cents": 118000,
            "batched_on": "2028-06-19",
        },
    ),
    (
        "salt_food_safety_declaration",
        "rejected>declared",
        {
            "code": "SFSD-52",
            "standard_kind": "food_grade",
            "certificate_count": 11,
            "declaration_cents": 23900,
            "declared_on": "2028-06-14",
        },
    ),
    (
        "salt_silo_receipt",
        "caked>received",
        {
            "code": "SSR-63",
            "silo_name": "Estuary salt silos",
            "cell_count": 8,
            "stored_weight_grams": 14250000000,
            "storage_cents": 132000,
            "received_on": "2028-06-20",
        },
    ),
    (
        "salt_deicing_delivery",
        "delivered>loaded",
        {
            "code": "SDD-74",
            "depot_name": "Northern highways depot",
            "truck_count": 46,
            "delivery_grams": 1150000000,
            "delivery_cents": 203000,
            "delivered_on": "2028-06-24",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_salt_bulk_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_salt_bulk_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "salt_bulk_consignment",
        {
            "reference": "SLT-619-R1",
            "salt_kind": "solar_salt",
            "grade_kind": "chlor_alkali",
            "freight_cents": 1935000,
        },
        {
            "reference": "SLT-619-R2",
            "salt_kind": "rock_salt",
            "grade_kind": "chlor_alkali",
            "freight_cents": 1470000,
        },
    )
    child = seed(
        "salt_stockpile_lot",
        salt_bulk_consignment=pid,
        code="SSPL-18-R1",
        salt_pan_name="Kestrel salt pans",
        pile_count=7,
        lot_cents=428000,
    )
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "washed")
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "stockpiled")
    engine.transition(ACTOR, "salt_stockpile_lot", child["id"], "loaded")
    seed(
        "salt_purity_assay",
        salt_bulk_consignment=pid,
        code="SPA-29-R1",
        assay_cents=47600,
    )
    assert salt_bulk_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "stockpile_lot_by_salt_pan_name": {"Kestrel salt pans": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert salt_bulk_logistics_by_salt_kind(engine, ACTOR) == {
        "freight_cents_by_salt_kind": {"solar_salt": 1935000},
        "freight_total_cents": 3405000,
        "freight_known": 2,
    }
    assert salt_bulk_logistics_stockpile_lot_costs(engine, ACTOR) == {
        "loaded_stockpile_lot_totals": {
            "lot_cents": 428000,
            "pile_count": 7,
        },
        "assay_cents_by_state": {"sampled": 47600},
    }
