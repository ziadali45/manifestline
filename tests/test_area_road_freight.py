"""Outcome tests for the road_freight catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_road_freight import (
    haulage_pipeline,
    haulage_revenue_by_pickup,
    road_costs,
)


def test_haulage_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "haulage_order",
        {
            "reference": "HO-810",
            "pickup_place": "Alexandria port",
            "delivery_place": "6th of October City",
            "pallets": 26,
            "gross_grams": 21000000,
            "haulage_cents": 185000,
            "collect_on": "2027-03-02",
        },
        invalid="delivered",
        valid="dispatched",
        duplicate=True,
    )


def test_truck_assignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "truck_assignment",
        {
            "registration": "EG-48291",
            "driver_name": "K. Mansour",
            "trailer_type": "curtain",
            "capacity_grams": 24000000,
            "day_rate_cents": 45000,
            "assigned_on": "2027-03-02",
        },
        invalid="completed",
        valid="en_route",
    )


def test_driver_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "driver_record",
        {
            "code": "DRV-114",
            "full_name": "Karim Mansour",
            "licence_number": "LIC-77821",
            "licence_expiry": "2029-05-01",
            "weekly_hours": 48,
            "wage_cents": 320000,
        },
        invalid="expired",
        valid="active",
        duplicate=True,
    )


def test_cmr_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cmr_note",
        {
            "number": "CMR-2027-091",
            "consignor": "Acme Exports",
            "consignee_name": "Buyer GmbH",
            "packages": 26,
            "gross_grams": 21000000,
            "declared_value_cents": 2400000,
            "issued_on": "2027-03-02",
        },
        invalid="disputed",
        valid="signed",
        duplicate=True,
    )


def test_road_toll_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "road_toll",
        {
            "reference": "TOLL-66",
            "toll_road": "Cairo-Alexandria desert road",
            "country": "EG",
            "amount_cents": 12500,
            "distance_km": 220,
            "tolled_on": "2027-03-02",
        },
        invalid="disputed",
        valid="invoiced",
        duplicate=True,
    )


def test_road_delivery_appointment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "road_delivery_appointment",
        {
            "reference": "RDA-18",
            "warehouse": "October DC",
            "window_on": "2027-03-03",
            "bay_number": "B7",
            "waiting_minutes": 35,
            "detention_cents": 6000,
        },
        invalid="completed",
        valid="confirmed",
        duplicate=True,
    )


def test_vehicle_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "vehicle_inspection",
        {
            "code": "VI-209",
            "registration": "EG-48291",
            "inspected_on": "2027-02-20",
            "inspector": "A. Farouk",
            "odometer_km": 412000,
            "defect_count": 1,
            "fee_cents": 15000,
        },
        invalid="rectified",
        valid="passed",
        duplicate=True,
    )


def test_subcontractor_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "subcontractor_rate",
        {
            "code": "SCR-ALX-OCT",
            "lane_from": "Alexandria",
            "lane_to": "6th of October City",
            "rate_cents": 170000,
            "fuel_surcharge_bp": 800,
            "min_pallets": 10,
            "valid_until": "2027-06-30",
        },
        invalid="expired",
        valid="agreed",
        duplicate=True,
    )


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
