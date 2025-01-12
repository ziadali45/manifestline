"""Outcome tests for the agri_bulk catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_agri_bulk import REGISTRY

BEHAVIOUR_CASES = (
    (
        "agri_bulk_shipment",
        "in_transit>loading",
        {
            "reference": "AB-100",
            "commodity": "milling wheat",
            "cargo_type": "grain",
            "quantity_grams": 25000000000,
            "freight_cents": 18500000,
            "load_on": "2027-04-05",
            "discharge_on": "2027-04-24",
        },
    ),
    (
        "grain_silo_lot",
        "blended>stored",
        {
            "code": "GSL-7",
            "silo_name": "Alexandria silo 4",
            "quantity_grams": 8000000000,
            "moisture_bp": 1250,
            "storage_cents": 640000,
            "received_on": "2027-04-25",
        },
    ),
    (
        "agri_load_survey",
        "reported>surveying",
        {
            "code": "ALS-3",
            "surveyor": "H. Nasser",
            "loaded_grams": 24950000000,
            "draft_mm": 11200,
            "fee_cents": 220000,
            "surveyed_on": "2027-04-06",
        },
    ),
    (
        "grain_moisture_test",
        "passed>testing",
        {
            "code": "GMT-9",
            "lab_name": "Delta Grain Lab",
            "moisture_bp": 1250,
            "protein_bp": 1180,
            "fee_cents": 35000,
            "tested_on": "2027-04-26",
        },
    ),
    (
        "agri_hold_inspection",
        "passed>inspecting",
        {
            "code": "AHI-2",
            "vessel_name": "MV Nile Harvest",
            "hold_count": 5,
            "inspector": "S. Farouk",
            "fee_cents": 150000,
            "inspected_on": "2027-04-04",
        },
    ),
    (
        "fertilizer_bulk_lot",
        "bagged>stored",
        {
            "code": "FBL-5",
            "product_name": "urea 46%",
            "quantity_grams": 5000000000,
            "bag_count": 100000,
            "value_cents": 175000000,
            "received_on": "2027-04-25",
        },
    ),
    (
        "grain_fumigation_record",
        "aerating>treating",
        {
            "code": "GFR-4",
            "treatment_name": "phosphine fumigation",
            "dose_grams": 24000,
            "cost_cents": 280000,
            "treated_on": "2027-04-27",
            "clearance_on": "2027-05-04",
        },
    ),
    (
        "bulk_discharge_record",
        "completed>discharging",
        {
            "code": "BDR-6",
            "terminal_name": "Alexandria bulk terminal",
            "discharged_grams": 24800000000,
            "shortfall_bp": 80,
            "discharge_cents": 12400000,
            "discharged_on": "2027-04-24",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_agri_bulk_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_agri_bulk_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "agri_bulk_shipment",
        reference="AB-R1",
        commodity="milling wheat",
        cargo_type="grain",
        quantity_grams=25000000000,
        freight_cents=18000000,
    )
    cancelled = seed(
        "agri_bulk_shipment",
        reference="AB-R2",
        commodity="soybeans",
        cargo_type="oilseed",
        quantity_grams=10000000000,
        freight_cents=7000000,
    )
    engine.transition(ACTOR, "agri_bulk_shipment", cancelled["id"], "cancelled")
    discharge = seed(
        "bulk_discharge_record",
        agri_bulk_shipment=shipment["id"],
        code="BDR-R1",
        terminal_name="Alexandria bulk terminal",
        discharged_grams=24800000000,
        discharge_cents=12400000,
    )
    for state in ("discharging", "completed", "closed"):
        engine.transition(ACTOR, "bulk_discharge_record", discharge["id"], state)
    seed(
        "grain_silo_lot",
        agri_bulk_shipment=shipment["id"],
        code="GSL-R1",
        silo_name="Alexandria silo 4",
        quantity_grams=8000000000,
        storage_cents=640000,
    )
    assert REGISTRY["agri-bulk-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "cancelled": 1},
        "silo_lots_by_state": {"received": 1},
        "discharge_records_by_state": {"closed": 1},
    }
    assert REGISTRY["agri-freight-by-cargo-type"](engine, ACTOR) == {
        "freight_cents_by_cargo_type": {"grain": 18000000},
        "freight": 25000000,
        "freight_known": 2,
    }
    assert REGISTRY["agri-discharge-costs"](engine, ACTOR) == {
        "closed_discharge_totals": {"discharge_cents": 12400000, "discharged_grams": 24800000000},
        "silo_storage_cents_by_state": {"received": 640000},
    }
