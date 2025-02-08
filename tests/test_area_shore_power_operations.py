"""Outcome tests for the shore_power_operations catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_shore_power_operations import (
    shore_power_operations_by_supply_kind,
    shore_power_operations_metering_costs,
    shore_power_operations_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "shore_power_connection",
        "supplying>cable_connected",
        {
            "reference": "SHO-260",
            "supply_kind": "ac_60hz",
            "vessel_kind": "cruise",
            "cable_count": 4,
            "freight_cents": 1680000,
            "connect_on": "2027-08-07",
        },
    ),
    (
        "shore_power_meter_reading",
        "invoiced>read",
        {
            "code": "SPM-41",
            "meter_name": "Berth 7 main meter",
            "energy_units_count": 48200,
            "load_factor_bp": 7350,
            "reading_cents": 291000,
            "read_on": "2027-08-08",
        },
    ),
    (
        "shore_power_cable_inspection",
        "passed>inspected",
        {
            "code": "SCI-15",
            "cable_kind": "flexible",
            "insulation_mm": 48,
            "defect_count": 2,
            "inspection_cents": 68000,
            "inspected_on": "2027-08-06",
        },
    ),
    (
        "shore_power_substation_maintenance",
        "returned>isolated",
        {
            "code": "SSM-22",
            "asset_name": "Quay substation 2",
            "transformer_count": 3,
            "load_bp": 6100,
            "maintenance_cents": 154000,
            "maintained_on": "2027-08-11",
        },
    ),
    (
        "shore_power_tariff_contract",
        "active>signed",
        {
            "code": "SPT-30",
            "tariff_kind": "peak",
            "discount_bp": 850,
            "berth_count": 6,
            "contract_cents": 720000,
            "signed_on": "2027-08-01",
        },
    ),
    (
        "shore_power_fault_report",
        "closed>diagnosed",
        {
            "code": "SPF-58",
            "fault_kind": "connector_damage",
            "fault_count": 3,
            "repair_cents": 97000,
            "reported_on": "2027-08-08",
        },
    ),
    (
        "shore_power_emissions_saving",
        "reported>verified",
        {
            "code": "SPE-66",
            "pollutant": "co2",
            "avoided_grams": 128000000,
            "saving_bp": 9200,
            "verification_cents": 45000,
            "calculated_on": "2027-08-09",
        },
    ),
    (
        "shore_power_berth_upgrade",
        "commissioned>approved",
        {
            "code": "SPU-74",
            "upgrade_kind": "capacity_increase",
            "contractor_name": "VoltHarbour Contractors",
            "capacity_units_count": 12,
            "upgrade_cents": 2450000,
            "completed_on": "2027-09-20",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_shore_power_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_shore_power_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "shore_power_connection",
        {
            "reference": "SHO-260-R1",
            "supply_kind": "ac_60hz",
            "vessel_kind": "cruise",
            "freight_cents": 1680000,
        },
        {
            "reference": "SHO-260-R2",
            "supply_kind": "ac_50hz",
            "vessel_kind": "cruise",
            "freight_cents": 940000,
        },
    )
    child = seed(
        "shore_power_meter_reading",
        shore_power_connection=pid,
        code="SPM-41-R1",
        meter_name="Berth 7 main meter",
        energy_units_count=48200,
        reading_cents=291000,
    )
    engine.transition(ACTOR, "shore_power_meter_reading", child["id"], "read")
    engine.transition(ACTOR, "shore_power_meter_reading", child["id"], "validated")
    engine.transition(ACTOR, "shore_power_meter_reading", child["id"], "invoiced")
    seed(
        "shore_power_fault_report",
        shore_power_connection=pid,
        code="SPF-58-R1",
        fault_kind="connector_damage",
        repair_cents=97000,
    )
    assert shore_power_operations_pipeline(engine, ACTOR) == {
        "connections_by_state": {"booked": 1, "cancelled": 1},
        "shore_power_meter_reading_by_state": {"invoiced": 1},
        "shore_power_fault_report_by_fault_kind": {"connector_damage": 1},
    }
    assert shore_power_operations_by_supply_kind(engine, ACTOR) == {
        "freight_cents_by_supply_kind": {"ac_60hz": 1680000},
        "freight_total_cents": 2620000,
        "freight_known": 2,
    }
    assert shore_power_operations_metering_costs(engine, ACTOR) == {
        "invoiced_shore_power_meter_reading_totals": {
            "reading_cents": 291000,
            "energy_units_count": 48200,
        },
        "repair_cents_by_state": {"reported": 97000},
    }
