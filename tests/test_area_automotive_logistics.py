"""Outcome tests for the automotive_logistics catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_automotive_logistics import REGISTRY


def test_vehicle_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vehicle_shipment",
        "delivered>loaded",
        reference="VS-200",
        manufacturer="Nile Motors",
        model_range="Sedan and SUV",
        vehicle_count=240,
        freight_cents=9600000,
        origin_port="EGALY",
        destination_port="DEHAM",
        load_on="2027-05-01",
    )


def test_vehicle_unit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vehicle_unit",
        "delivered>inspected",
        code="WVWZZZ1KZAW000001",
        make_name="Nile",
        model_name="Sedan LX",
        colour="pearl white",
        weight_grams=1420000,
        value_cents=1850000,
        received_on="2027-04-28",
    )


def test_vehicle_damage_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vehicle_damage_report",
        "closed>assessed",
        reference="VD-31",
        damage_type="dent",
        severity="major",
        labour_minutes=240,
        repair_cents=145000,
        reported_on="2027-05-03",
    )


def test_car_carrier_voyage_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "car_carrier_voyage",
        "completed>loading",
        code="CCV-8",
        vessel_name="MV Carrier Star",
        capacity_vehicles=4200,
        loaded_vehicles=3980,
        freight_cents=12500000,
        sail_on="2027-05-02",
    )


def test_compound_storage_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compound_storage",
        "released>stored",
        code="CS-14",
        compound_name="Port compound B",
        bay_count=260,
        storage_cents=390000,
        stored_on="2027-04-25",
        release_on="2027-05-01",
    )


def test_pdi_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "pdi_inspection",
        "passed>inspecting",
        code="PDI-6",
        inspector="K. Adel",
        defect_count=2,
        fee_cents=8500,
        inspected_on="2027-04-29",
    )


def test_parts_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "parts_shipment",
        "delivered>dispatched",
        reference="PS-77",
        supplier_name="Delta Components",
        part_number="BRK-220",
        crate_count=18,
        weight_grams=640000,
        freight_cents=210000,
        dispatch_on="2027-05-04",
    )


def test_battery_transport_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "battery_transport_record",
        "delivered>approved",
        code="BTR-4",
        chemistry="lfp",
        charge_bp=3000,
        pack_count=96,
        handling_cents=480000,
        declared_on="2027-04-30",
    )


def test_automotive_logistics_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine,
        "vehicle_shipment",
        reference="VS-R1",
        manufacturer="Nile Motors",
        vehicle_count=240,
        freight_cents=9600000,
    )
    cancelled = make(
        engine,
        "vehicle_shipment",
        reference="VS-R2",
        manufacturer="Atlas Auto",
        vehicle_count=80,
        freight_cents=2000000,
    )
    engine.transition(ACTOR, "vehicle_shipment", cancelled["id"], "cancelled")
    unit = make(
        engine,
        "vehicle_unit",
        vehicle_shipment=shipment["id"],
        code="VIN-R1",
        make_name="Nile",
        model_name="Sedan LX",
    )
    damage = make(
        engine,
        "vehicle_damage_report",
        vehicle_unit=unit["id"],
        reference="VD-R1",
        damage_type="dent",
        severity="major",
        labour_minutes=240,
        repair_cents=145000,
    )
    for state in ("assessed", "repaired", "closed"):
        engine.transition(ACTOR, "vehicle_damage_report", damage["id"], state)
    make(
        engine,
        "parts_shipment",
        reference="PS-R1",
        supplier_name="Delta Components",
        part_number="BRK-220",
        freight_cents=210000,
    )
    assert REGISTRY["automotive-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "cancelled": 1},
        "units_by_state": {"received": 1},
        "damage_by_severity": {"major": 1},
    }
    assert REGISTRY["automotive-freight-by-manufacturer"](engine, ACTOR) == {
        "freight_cents_by_manufacturer": {"Nile Motors": 9600000},
        "freight": 11600000,
        "freight_known": 2,
    }
    assert REGISTRY["automotive-damage-costs"](engine, ACTOR) == {
        "closed_damage_totals": {"repair_cents": 145000, "labour_minutes": 240},
        "parts_freight_cents_by_supplier": {"Delta Components": 210000},
    }
