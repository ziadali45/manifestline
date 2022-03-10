"""Outcome tests for the rail_freight catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_rail_freight import (
    rail_delay_costs,
    rail_freight_by_origin,
    rail_pipeline,
)


def test_rail_consignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rail_consignment",
        {
            "reference": "RC-700",
            "origin_station": "Alexandria",
            "destination_station": "Khartoum",
            "wagons": 12,
            "gross_grams": 480000000,
            "freight_cents": 1800000,
            "departs_on": "2027-03-04",
        },
        invalid="delivered",
        valid="in_transit",
        duplicate=True,
    )


def test_wagon_assignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "wagon_assignment",
        {
            "number": "WGN-55021",
            "wagon_type": "covered",
            "capacity_grams": 60000000,
            "hire_cents": 95000,
            "assigned_on": "2027-03-03",
        },
        invalid="released",
        valid="coupled",
        duplicate=True,
    )


def test_rail_schedule_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rail_schedule",
        {
            "reference": "RS-44",
            "train_number": "T-901",
            "origin_station": "Alexandria",
            "destination_station": "Khartoum",
            "departs_on": "2027-03-04",
            "arrives_on": "2027-03-09",
            "slots": 30,
        },
        invalid="arrived",
        valid="confirmed",
        duplicate=True,
    )


def test_border_transhipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "border_transhipment",
        {
            "reference": "BT-19",
            "border_station": "Wadi Halfa",
            "gauge_from_mm": 1435,
            "gauge_to_mm": 1067,
            "dwell_hours": 36,
            "handling_cents": 210000,
            "arrived_on": "2027-03-07",
        },
        invalid="released",
        valid="inspecting",
        duplicate=True,
    )


def test_rail_tariff_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rail_tariff",
        {
            "code": "RT-ALX-KRT",
            "origin_station": "Alexandria",
            "destination_station": "Khartoum",
            "rate_cents": 4200,
            "valid_from": "2027-01-01",
            "valid_until": "2027-12-31",
            "discount_bp": 500,
            "min_grams": 10000000,
        },
        invalid="withdrawn",
        valid="published",
        duplicate=True,
    )


def test_train_slot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "train_slot",
        {
            "code": "SLOT-901-A",
            "wagon_capacity": 12,
            "price_cents": 600000,
            "slot_on": "2027-03-04",
        },
        invalid="cancelled",
        valid="reserved",
        duplicate=True,
    )


def test_rail_delay_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rail_delay",
        {
            "reference": "RD-23",
            "cause": "border",
            "delay_minutes": 2160,
            "compensation_cents": 75000,
            "reported_on": "2027-03-08",
        },
        invalid="closed",
        valid="investigating",
        duplicate=True,
    )


def test_intermodal_transfer_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "intermodal_transfer",
        {
            "reference": "IMT-31",
            "from_mode": "rail",
            "to_mode": "road",
            "lifts": 12,
            "handling_cents": 144000,
            "transfer_on": "2027-03-10",
        },
        invalid="completed",
        valid="lifted",
        duplicate=True,
    )


def test_rail_freight_reports_exact(engine: Engine) -> None:
    consignment = make(
        engine,
        "rail_consignment",
        reference="RC-R1",
        origin_station="Alexandria",
        destination_station="Khartoum",
        wagons=12,
        freight_cents=1800000,
    )
    cancelled = make(
        engine,
        "rail_consignment",
        reference="RC-R2",
        origin_station="Cairo",
        destination_station="Aswan",
        wagons=4,
        freight_cents=200000,
    )
    engine.transition(ACTOR, "rail_consignment", cancelled["id"], "cancelled")
    make(
        engine,
        "rail_delay",
        rail_consignment=consignment["id"],
        reference="RD-R1",
        cause="border",
        delay_minutes=2160,
        compensation_cents=75000,
    )
    assert rail_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "delays_by_cause": {"border": 1},
        "slots_by_state": {},
    }
    assert rail_freight_by_origin(engine, ACTOR) == {
        "freight_cents_by_origin": {"Alexandria": 1800000},
        "freight_total_cents": 2000000,
        "freight_known": 2,
    }
    assert rail_delay_costs(engine, ACTOR) == {
        "compensation_cents_by_cause": {"border": 75000},
        "delay_totals": {"delay_minutes": 2160, "compensation_cents": 75000},
    }
