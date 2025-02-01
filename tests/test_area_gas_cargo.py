"""Outcome tests for the gas_cargo catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_gas_cargo import REGISTRY

BEHAVIOUR_CASES = (
    (
        "gas_cargo_shipment",
        "discharged>loaded",
        {
            "reference": "GAS-100",
            "gas_name": "liquefied petroleum gas",
            "cargo_form": "lpg",
            "cylinder_count": 240,
            "freight_cents": 920000,
            "load_on": "2027-05-01",
            "discharge_on": "2027-05-09",
        },
    ),
    (
        "gas_cylinder_batch",
        "dispatched>filled",
        {
            "code": "GCB-7",
            "cylinder_count": 240,
            "test_pressure_bar": 250,
            "fill_bp": 9200,
            "value_cents": 3600000,
            "filled_on": "2027-04-28",
        },
    ),
    (
        "gas_purity_assay",
        "certified>analysing",
        {
            "code": "GPA-3",
            "methane_bp": 9650,
            "moisture_ppm": 42,
            "lab_name": "Portside Gas Lab",
            "fee_cents": 85000,
            "sampled_on": "2027-04-29",
        },
    ),
    (
        "boil_off_record",
        "closed>assessed",
        {
            "code": "BOR-5",
            "loss_grams": 1250000,
            "loss_bp": 180,
            "cargo_value_cents": 5400000,
            "recorded_on": "2027-05-10",
        },
    ),
    (
        "gas_terminal_slot",
        "used>confirmed",
        {
            "code": "GTS-9",
            "terminal_name": "Alexandria gas terminal",
            "berth": "Berth 4",
            "window_hours": 18,
            "fee_cents": 275000,
            "slot_on": "2027-05-01",
        },
    ),
    (
        "cryogenic_tank_inspection",
        "passed>inspecting",
        {
            "code": "CTI-2",
            "tank_serial": "CRYO-881",
            "insulation_mm": 120,
            "vacuum_bp": 9800,
            "fee_cents": 140000,
            "inspected_on": "2027-04-15",
            "next_due_on": "2029-04-15",
        },
    ),
    (
        "gas_odorisation_record",
        "verified>dosed",
        {
            "code": "GOR-4",
            "odorant_name": "ethyl mercaptan",
            "dose_grams": 8500,
            "cost_cents": 46000,
            "dosed_on": "2027-04-30",
        },
    ),
    (
        "gas_supply_nomination",
        "delivered>confirmed",
        {
            "code": "GSN-6",
            "nominated_grams": 50000000,
            "tolerance_bp": 500,
            "contract_value_cents": 7200000,
            "delivery_on": "2027-05-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_gas_cargo_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_gas_cargo_reports_exact(engine: Engine, seed) -> None:
    main = seed(
        "gas_cargo_shipment",
        reference="GAS-R1",
        gas_name="liquefied petroleum gas",
        cargo_form="lpg",
        cylinder_count=240,
        freight_cents=920000,
    )
    excluded = seed(
        "gas_cargo_shipment",
        reference="GAS-R2",
        gas_name="liquefied natural gas",
        cargo_form="lng",
        cylinder_count=80,
        freight_cents=410000,
    )
    engine.transition(ACTOR, "gas_cargo_shipment", excluded["id"], "cancelled")
    child = seed(
        "boil_off_record",
        gas_cargo_shipment=main["id"],
        code="BOR-R1",
        loss_grams=1250000,
        cargo_value_cents=5400000,
    )
    for state in ("assessed", "claimed", "closed"):
        engine.transition(ACTOR, "boil_off_record", child["id"], state)
    seed(
        "gas_cylinder_batch",
        gas_cargo_shipment=main["id"],
        code="GCB-R1",
        cylinder_count=240,
        value_cents=3600000,
    )
    assert REGISTRY["gas-cargo-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1, "cancelled": 1},
        "cylinder_batches_by_state": {"registered": 1},
        "boil_off_records_by_state": {"closed": 1},
    }
    assert REGISTRY["gas-freight-by-cargo-form"](engine, ACTOR) == {
        "freight_cents_by_cargo_form": {"lpg": 920000},
        "freight": 1330000,
        "freight_known": 2,
    }
    assert REGISTRY["gas-boil-off-costs"](engine, ACTOR) == {
        "closed_boil_off_totals": {"cargo_value_cents": 5400000, "loss_grams": 1250000},
        "cylinder_batch_value_cents_by_state": {"registered": 3600000},
    }
