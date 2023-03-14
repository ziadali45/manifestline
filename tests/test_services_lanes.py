"""Lane position services: exact cross-record outcomes."""

from __future__ import annotations

from conftest import ACTOR
from manifestline import services_lanes
from manifestline.engine import Engine


def test_pharma_excursion_position(engine: Engine, seed) -> None:
    shipment = seed(
        "pharma_shipment",
        reference="PH-S1",
        product_name="vaccines",
        batch_number="B-9",
        storage_class="frozen",
        freight_cents=920000,
    )
    seed(
        "excursion_assessment",
        pharma_shipment=shipment["id"],
        reference="EX-A1",
        excursion_minutes=45,
        cargo_value_cents=2400000,
    )
    closed = seed(
        "excursion_assessment",
        pharma_shipment=shipment["id"],
        reference="EX-A2",
        excursion_minutes=15,
        cargo_value_cents=800000,
    )
    engine.transition(ACTOR, "excursion_assessment", closed["id"], "assessing")
    engine.transition(ACTOR, "excursion_assessment", closed["id"], "released")
    position = services_lanes.pharma_excursion_position(engine, ACTOR, shipment["id"])
    assert position["excursions"] == 2
    assert position["open_excursions"] == 1
    assert position["excursion_minutes"] == 60
    assert position["cargo_at_risk_cents"] == 2400000
    assert position["storage_class"] == "frozen"


def test_tank_maintenance_position(engine: Engine, seed) -> None:
    unit = seed("tank_unit", code="TU-7", capacity_litres=24000, lining="stainless")
    repair = seed(
        "tank_repair_order",
        tank_unit=unit["id"],
        reference="TRO-1",
        defect="valve leak",
        labour_minutes=180,
        repair_cents=45000,
    )
    for state in ("quoted", "approved", "in_repair", "completed"):
        engine.transition(ACTOR, "tank_repair_order", repair["id"], state)
    seed("tank_repair_order", tank_unit=unit["id"], reference="TRO-2", defect="lining wear")
    test = seed(
        "tank_periodic_test", tank_unit=unit["id"], code="TPT-1", test_type="leak", fee_cents=12000
    )
    engine.transition(ACTOR, "tank_periodic_test", test["id"], "testing")
    engine.transition(ACTOR, "tank_periodic_test", test["id"], "failed")
    position = services_lanes.tank_maintenance_position(engine, ACTOR, unit["id"])
    assert position["repair_orders"] == 2
    assert position["open_repairs"] == 1
    assert position["repair_cents"] == 45000
    assert position["labour_minutes"] == 180
    assert position["failed_tests"] == 1
    assert position["test_fees_cents"] == 12000


def test_vehicle_damage_position(engine: Engine, seed) -> None:
    shipment = seed(
        "vehicle_shipment",
        reference="VS-1",
        manufacturer="Acme",
        vehicle_count=2,
        freight_cents=1500000,
    )
    unit_a = seed(
        "vehicle_unit",
        vehicle_shipment=shipment["id"],
        code="VU-1",
        make_name="Acme",
        model_name="Sedan",
        value_cents=2000000,
    )
    seed(
        "vehicle_unit",
        vehicle_shipment=shipment["id"],
        code="VU-2",
        make_name="Acme",
        model_name="Wagon",
        value_cents=2600000,
    )
    seed(
        "vehicle_damage_report",
        vehicle_unit=unit_a["id"],
        reference="VDR-1",
        damage_type="scratch",
        severity="minor",
        repair_cents=18000,
    )
    position = services_lanes.vehicle_damage_position(engine, ACTOR, shipment["id"])
    assert position["units"] == 2
    assert position["cargo_value_cents"] == 4600000
    assert position["open_damage_reports"] == 1
    assert position["repair_cents"] == 18000
    assert position["damage_rate_bp"] == 5000


def test_bonded_duty_position(engine: Engine, seed) -> None:
    warehouse = seed("bonded_warehouse", code="BW-1", name="North bond")
    lot = seed(
        "bonded_stock_lot",
        bonded_warehouse=warehouse["id"],
        reference="BSL-1",
        commodity="spirits",
        quantity=100,
        duty_suspended_cents=750000,
    )
    release = seed(
        "bonded_release_order",
        bonded_stock_lot=lot["id"],
        reference="BRO-1",
        release_quantity=25,
        duty_paid_cents=187500,
    )
    for state in ("approved", "released"):
        engine.transition(ACTOR, "bonded_release_order", release["id"], state)
    position = services_lanes.bonded_duty_position(engine, ACTOR, lot["id"])
    assert position["released_quantity"] == 25
    assert position["remaining_quantity"] == 75
    assert position["release_bp"] == 2500
    assert position["duty_paid_cents"] == 187500


def test_feeder_rotation_position(engine: Engine, seed) -> None:
    service = seed(
        "feeder_service", code="FS-9", name="North loop", rotation="RTM-HAM-GOT", frequency="weekly"
    )
    voyage = seed(
        "feeder_voyage",
        feeder_service=service["id"],
        reference="FV-1",
        vessel_name="Baltic Star",
        teu_loaded=320,
        teu_discharged=300,
    )
    for state in ("departed", "arrived", "completed"):
        engine.transition(ACTOR, "feeder_voyage", voyage["id"], state)
    seed("feeder_voyage", feeder_service=service["id"], reference="FV-2", vessel_name="Baltic Star")
    position = services_lanes.feeder_rotation_position(engine, ACTOR, service["id"])
    assert position["voyages"] == 2
    assert position["completed_voyages"] == 1
    assert position["teu_balance"] == 20
    assert position["completion_bp"] == 5000


def test_exhibition_reexport_position(engine: Engine, seed) -> None:
    shipment = seed(
        "exhibition_shipment",
        reference="ES-1",
        exhibitor_name="Gallery Nine",
        fair_name="Art Basel",
        venue_city="Basel",
        freight_cents=640000,
    )
    entry = seed(
        "exhibition_customs_entry",
        exhibition_shipment=shipment["id"],
        reference="ECE-1",
        entry_kind="ata_carnet",
        duty_cents=210000,
        reexport_due_on="2027-09-30",
    )
    engine.transition(ACTOR, "exhibition_customs_entry", entry["id"], "lodged")
    engine.transition(ACTOR, "exhibition_customs_entry", entry["id"], "cleared")
    position = services_lanes.exhibition_reexport_position(engine, ACTOR, shipment["id"])
    assert position["open_entries"] == 1
    assert position["temporary_entries"] == 1
    assert position["duty_at_risk_cents"] == 210000
    assert position["earliest_reexport_due_on"] == "2027-09-30"
