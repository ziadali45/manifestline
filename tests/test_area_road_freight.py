"""Outcome tests for the road_freight catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_road_freight import (
    haulage_pipeline,
    haulage_revenue_by_pickup,
    road_costs,
)


def test_haulage_order_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "haulage_order",
        reference="HO-810",
        pickup_place="Alexandria port",
        delivery_place="6th of October City",
        pallets=26,
        gross_grams=21000000,
        haulage_cents=185000,
        collect_on="2027-03-02",
    )
    assert row["state"] == "booked"
    assert row["reference"] == "HO-810"
    assert row["pickup_place"] == "Alexandria port"
    assert row["delivery_place"] == "6th of October City"
    assert row["pallets"] == 26
    assert row["gross_grams"] == 21000000
    assert row["haulage_cents"] == 185000
    assert row["collect_on"] == "2027-03-02"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "haulage_order", row["id"], "delivered")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "haulage_order",
            reference="HO-810",
            pickup_place="Alexandria port",
            delivery_place="6th of October City",
            pallets=26,
            gross_grams=21000000,
            haulage_cents=185000,
            collect_on="2027-03-02",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "haulage_order", row["id"], "dispatched")
    assert moved["state"] == "dispatched"
    assert engine.get(ACTOR, "haulage_order", row["id"])["id"] == row["id"]


def test_truck_assignment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "truck_assignment",
        registration="EG-48291",
        driver_name="K. Mansour",
        trailer_type="curtain",
        capacity_grams=24000000,
        day_rate_cents=45000,
        assigned_on="2027-03-02",
    )
    assert row["state"] == "assigned"
    assert row["registration"] == "EG-48291"
    assert row["driver_name"] == "K. Mansour"
    assert row["trailer_type"] == "curtain"
    assert row["capacity_grams"] == 24000000
    assert row["day_rate_cents"] == 45000
    assert row["assigned_on"] == "2027-03-02"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "truck_assignment", row["id"], "completed")
    assert caught.value.code == "invalid_transition"
    moved = engine.transition(ACTOR, "truck_assignment", row["id"], "en_route")
    assert moved["state"] == "en_route"
    assert engine.get(ACTOR, "truck_assignment", row["id"])["id"] == row["id"]


def test_driver_record_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "driver_record",
        code="DRV-114",
        full_name="Karim Mansour",
        licence_number="LIC-77821",
        licence_expiry="2029-05-01",
        weekly_hours=48,
        wage_cents=320000,
    )
    assert row["state"] == "applied"
    assert row["code"] == "DRV-114"
    assert row["full_name"] == "Karim Mansour"
    assert row["licence_number"] == "LIC-77821"
    assert row["licence_expiry"] == "2029-05-01"
    assert row["weekly_hours"] == 48
    assert row["wage_cents"] == 320000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "driver_record", row["id"], "expired")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "driver_record",
            code="DRV-114",
            full_name="Karim Mansour",
            licence_number="LIC-77821",
            licence_expiry="2029-05-01",
            weekly_hours=48,
            wage_cents=320000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "driver_record", row["id"], "active")
    assert moved["state"] == "active"
    assert engine.get(ACTOR, "driver_record", row["id"])["id"] == row["id"]


def test_cmr_note_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "cmr_note",
        number="CMR-2027-091",
        consignor="Acme Exports",
        consignee_name="Buyer GmbH",
        packages=26,
        gross_grams=21000000,
        declared_value_cents=2400000,
        issued_on="2027-03-02",
    )
    assert row["state"] == "issued"
    assert row["number"] == "CMR-2027-091"
    assert row["consignor"] == "Acme Exports"
    assert row["consignee_name"] == "Buyer GmbH"
    assert row["packages"] == 26
    assert row["gross_grams"] == 21000000
    assert row["declared_value_cents"] == 2400000
    assert row["issued_on"] == "2027-03-02"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "cmr_note", row["id"], "disputed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "cmr_note",
            number="CMR-2027-091",
            consignor="Acme Exports",
            consignee_name="Buyer GmbH",
            packages=26,
            gross_grams=21000000,
            declared_value_cents=2400000,
            issued_on="2027-03-02",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "cmr_note", row["id"], "signed")
    assert moved["state"] == "signed"
    assert engine.get(ACTOR, "cmr_note", row["id"])["id"] == row["id"]


def test_road_toll_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "road_toll",
        reference="TOLL-66",
        toll_road="Cairo-Alexandria desert road",
        country="EG",
        amount_cents=12500,
        distance_km=220,
        tolled_on="2027-03-02",
    )
    assert row["state"] == "incurred"
    assert row["reference"] == "TOLL-66"
    assert row["toll_road"] == "Cairo-Alexandria desert road"
    assert row["country"] == "EG"
    assert row["amount_cents"] == 12500
    assert row["distance_km"] == 220
    assert row["tolled_on"] == "2027-03-02"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "road_toll", row["id"], "disputed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "road_toll",
            reference="TOLL-66",
            toll_road="Cairo-Alexandria desert road",
            country="EG",
            amount_cents=12500,
            distance_km=220,
            tolled_on="2027-03-02",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "road_toll", row["id"], "invoiced")
    assert moved["state"] == "invoiced"
    assert engine.get(ACTOR, "road_toll", row["id"])["id"] == row["id"]


def test_road_delivery_appointment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "road_delivery_appointment",
        reference="RDA-18",
        warehouse="October DC",
        window_on="2027-03-03",
        bay_number="B7",
        waiting_minutes=35,
        detention_cents=6000,
    )
    assert row["state"] == "requested"
    assert row["reference"] == "RDA-18"
    assert row["warehouse"] == "October DC"
    assert row["window_on"] == "2027-03-03"
    assert row["bay_number"] == "B7"
    assert row["waiting_minutes"] == 35
    assert row["detention_cents"] == 6000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "road_delivery_appointment", row["id"], "completed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "road_delivery_appointment",
            reference="RDA-18",
            warehouse="October DC",
            window_on="2027-03-03",
            bay_number="B7",
            waiting_minutes=35,
            detention_cents=6000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "road_delivery_appointment", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "road_delivery_appointment", row["id"])["id"] == row["id"]


def test_vehicle_inspection_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "vehicle_inspection",
        code="VI-209",
        registration="EG-48291",
        inspected_on="2027-02-20",
        inspector="A. Farouk",
        odometer_km=412000,
        defect_count=1,
        fee_cents=15000,
    )
    assert row["state"] == "scheduled"
    assert row["code"] == "VI-209"
    assert row["registration"] == "EG-48291"
    assert row["inspected_on"] == "2027-02-20"
    assert row["inspector"] == "A. Farouk"
    assert row["odometer_km"] == 412000
    assert row["defect_count"] == 1
    assert row["fee_cents"] == 15000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "vehicle_inspection", row["id"], "rectified")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "vehicle_inspection",
            code="VI-209",
            registration="EG-48291",
            inspected_on="2027-02-20",
            inspector="A. Farouk",
            odometer_km=412000,
            defect_count=1,
            fee_cents=15000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "vehicle_inspection", row["id"], "passed")
    assert moved["state"] == "passed"
    assert engine.get(ACTOR, "vehicle_inspection", row["id"])["id"] == row["id"]


def test_subcontractor_rate_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "subcontractor_rate",
        code="SCR-ALX-OCT",
        lane_from="Alexandria",
        lane_to="6th of October City",
        rate_cents=170000,
        fuel_surcharge_bp=800,
        min_pallets=10,
        valid_until="2027-06-30",
    )
    assert row["state"] == "draft"
    assert row["code"] == "SCR-ALX-OCT"
    assert row["lane_from"] == "Alexandria"
    assert row["lane_to"] == "6th of October City"
    assert row["rate_cents"] == 170000
    assert row["fuel_surcharge_bp"] == 800
    assert row["min_pallets"] == 10
    assert row["valid_until"] == "2027-06-30"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "subcontractor_rate", row["id"], "expired")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "subcontractor_rate",
            code="SCR-ALX-OCT",
            lane_from="Alexandria",
            lane_to="6th of October City",
            rate_cents=170000,
            fuel_surcharge_bp=800,
            min_pallets=10,
            valid_until="2027-06-30",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "subcontractor_rate", row["id"], "agreed")
    assert moved["state"] == "agreed"
    assert engine.get(ACTOR, "subcontractor_rate", row["id"])["id"] == row["id"]


def test_road_freight_reports_exact(engine: Engine) -> None:
    order = make(
        engine,
        "haulage_order",
        reference="HO-R1",
        pickup_place="Alexandria port",
        delivery_place="6th of October City",
        pallets=26,
        haulage_cents=185000,
    )
    cancelled = make(
        engine,
        "haulage_order",
        reference="HO-R2",
        pickup_place="Cairo depot",
        delivery_place="Giza",
        pallets=8,
        haulage_cents=40000,
    )
    engine.transition(ACTOR, "haulage_order", cancelled["id"], "cancelled")
    make(
        engine,
        "road_toll",
        haulage_order=order["id"],
        reference="TOLL-R1",
        toll_road="Desert road",
        country="EG",
        amount_cents=12500,
    )
    make(
        engine,
        "road_delivery_appointment",
        haulage_order=order["id"],
        reference="RDA-R1",
        warehouse="October DC",
        window_on="2027-03-03",
        waiting_minutes=35,
        detention_cents=6000,
    )
    assert haulage_pipeline(engine, ACTOR) == {
        "orders_by_state": {"booked": 1, "cancelled": 1},
        "appointments_by_state": {"requested": 1},
        "inspections_by_state": {},
    }
    assert haulage_revenue_by_pickup(engine, ACTOR) == {
        "haulage_cents_by_pickup": {"Alexandria port": 185000},
        "haulage_total_cents": 225000,
        "haulage_known": 2,
    }
    assert road_costs(engine, ACTOR) == {
        "toll_cents_by_country": {"EG": 12500},
        "detention_totals": {"detention_cents": 6000, "waiting_minutes": 35},
    }
