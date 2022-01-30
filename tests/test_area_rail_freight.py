"""Outcome tests for the rail_freight catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_rail_freight import (
    rail_delay_costs,
    rail_freight_by_origin,
    rail_pipeline,
)


def test_rail_consignment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "rail_consignment",
        reference="RC-700",
        origin_station="Alexandria",
        destination_station="Khartoum",
        wagons=12,
        gross_grams=480000000,
        freight_cents=1800000,
        departs_on="2027-03-04",
    )
    assert row["state"] == "booked"
    assert row["reference"] == "RC-700"
    assert row["origin_station"] == "Alexandria"
    assert row["destination_station"] == "Khartoum"
    assert row["wagons"] == 12
    assert row["gross_grams"] == 480000000
    assert row["freight_cents"] == 1800000
    assert row["departs_on"] == "2027-03-04"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "rail_consignment", row["id"], "delivered")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "rail_consignment",
            reference="RC-700",
            origin_station="Alexandria",
            destination_station="Khartoum",
            wagons=12,
            gross_grams=480000000,
            freight_cents=1800000,
            departs_on="2027-03-04",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "rail_consignment", row["id"], "in_transit")
    assert moved["state"] == "in_transit"
    assert engine.get(ACTOR, "rail_consignment", row["id"])["id"] == row["id"]


def test_wagon_assignment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "wagon_assignment",
        number="WGN-55021",
        wagon_type="covered",
        capacity_grams=60000000,
        hire_cents=95000,
        assigned_on="2027-03-03",
    )
    assert row["state"] == "reserved"
    assert row["number"] == "WGN-55021"
    assert row["wagon_type"] == "covered"
    assert row["capacity_grams"] == 60000000
    assert row["hire_cents"] == 95000
    assert row["assigned_on"] == "2027-03-03"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "wagon_assignment", row["id"], "released")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "wagon_assignment",
            number="WGN-55021",
            wagon_type="covered",
            capacity_grams=60000000,
            hire_cents=95000,
            assigned_on="2027-03-03",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "wagon_assignment", row["id"], "coupled")
    assert moved["state"] == "coupled"
    assert engine.get(ACTOR, "wagon_assignment", row["id"])["id"] == row["id"]


def test_rail_schedule_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "rail_schedule",
        reference="RS-44",
        train_number="T-901",
        origin_station="Alexandria",
        destination_station="Khartoum",
        departs_on="2027-03-04",
        arrives_on="2027-03-09",
        slots=30,
    )
    assert row["state"] == "planned"
    assert row["reference"] == "RS-44"
    assert row["train_number"] == "T-901"
    assert row["origin_station"] == "Alexandria"
    assert row["destination_station"] == "Khartoum"
    assert row["departs_on"] == "2027-03-04"
    assert row["arrives_on"] == "2027-03-09"
    assert row["slots"] == 30
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "rail_schedule", row["id"], "arrived")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "rail_schedule",
            reference="RS-44",
            train_number="T-901",
            origin_station="Alexandria",
            destination_station="Khartoum",
            departs_on="2027-03-04",
            arrives_on="2027-03-09",
            slots=30,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "rail_schedule", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "rail_schedule", row["id"])["id"] == row["id"]


def test_border_transhipment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "border_transhipment",
        reference="BT-19",
        border_station="Wadi Halfa",
        gauge_from_mm=1435,
        gauge_to_mm=1067,
        dwell_hours=36,
        handling_cents=210000,
        arrived_on="2027-03-07",
    )
    assert row["state"] == "arrived_at_border"
    assert row["reference"] == "BT-19"
    assert row["border_station"] == "Wadi Halfa"
    assert row["gauge_from_mm"] == 1435
    assert row["gauge_to_mm"] == 1067
    assert row["dwell_hours"] == 36
    assert row["handling_cents"] == 210000
    assert row["arrived_on"] == "2027-03-07"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "border_transhipment", row["id"], "released")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "border_transhipment",
            reference="BT-19",
            border_station="Wadi Halfa",
            gauge_from_mm=1435,
            gauge_to_mm=1067,
            dwell_hours=36,
            handling_cents=210000,
            arrived_on="2027-03-07",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "border_transhipment", row["id"], "inspecting")
    assert moved["state"] == "inspecting"
    assert engine.get(ACTOR, "border_transhipment", row["id"])["id"] == row["id"]


def test_rail_tariff_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "rail_tariff",
        code="RT-ALX-KRT",
        origin_station="Alexandria",
        destination_station="Khartoum",
        rate_cents=4200,
        valid_from="2027-01-01",
        valid_until="2027-12-31",
        discount_bp=500,
        min_grams=10000000,
    )
    assert row["state"] == "draft"
    assert row["code"] == "RT-ALX-KRT"
    assert row["origin_station"] == "Alexandria"
    assert row["destination_station"] == "Khartoum"
    assert row["rate_cents"] == 4200
    assert row["valid_from"] == "2027-01-01"
    assert row["valid_until"] == "2027-12-31"
    assert row["discount_bp"] == 500
    assert row["min_grams"] == 10000000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "rail_tariff", row["id"], "withdrawn")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "rail_tariff",
            code="RT-ALX-KRT",
            origin_station="Alexandria",
            destination_station="Khartoum",
            rate_cents=4200,
            valid_from="2027-01-01",
            valid_until="2027-12-31",
            discount_bp=500,
            min_grams=10000000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "rail_tariff", row["id"], "published")
    assert moved["state"] == "published"
    assert engine.get(ACTOR, "rail_tariff", row["id"])["id"] == row["id"]


def test_train_slot_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "train_slot",
        code="SLOT-901-A",
        wagon_capacity=12,
        price_cents=600000,
        slot_on="2027-03-04",
    )
    assert row["state"] == "available"
    assert row["code"] == "SLOT-901-A"
    assert row["wagon_capacity"] == 12
    assert row["price_cents"] == 600000
    assert row["slot_on"] == "2027-03-04"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "train_slot", row["id"], "cancelled")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "train_slot",
            code="SLOT-901-A",
            wagon_capacity=12,
            price_cents=600000,
            slot_on="2027-03-04",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "train_slot", row["id"], "reserved")
    assert moved["state"] == "reserved"
    assert engine.get(ACTOR, "train_slot", row["id"])["id"] == row["id"]


def test_rail_delay_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "rail_delay",
        reference="RD-23",
        cause="border",
        delay_minutes=2160,
        compensation_cents=75000,
        reported_on="2027-03-08",
    )
    assert row["state"] == "reported"
    assert row["reference"] == "RD-23"
    assert row["cause"] == "border"
    assert row["delay_minutes"] == 2160
    assert row["compensation_cents"] == 75000
    assert row["reported_on"] == "2027-03-08"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "rail_delay", row["id"], "closed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "rail_delay",
            reference="RD-23",
            cause="border",
            delay_minutes=2160,
            compensation_cents=75000,
            reported_on="2027-03-08",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "rail_delay", row["id"], "investigating")
    assert moved["state"] == "investigating"
    assert engine.get(ACTOR, "rail_delay", row["id"])["id"] == row["id"]


def test_intermodal_transfer_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "intermodal_transfer",
        reference="IMT-31",
        from_mode="rail",
        to_mode="road",
        lifts=12,
        handling_cents=144000,
        transfer_on="2027-03-10",
    )
    assert row["state"] == "planned"
    assert row["reference"] == "IMT-31"
    assert row["from_mode"] == "rail"
    assert row["to_mode"] == "road"
    assert row["lifts"] == 12
    assert row["handling_cents"] == 144000
    assert row["transfer_on"] == "2027-03-10"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "intermodal_transfer", row["id"], "completed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "intermodal_transfer",
            reference="IMT-31",
            from_mode="rail",
            to_mode="road",
            lifts=12,
            handling_cents=144000,
            transfer_on="2027-03-10",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "intermodal_transfer", row["id"], "lifted")
    assert moved["state"] == "lifted"
    assert engine.get(ACTOR, "intermodal_transfer", row["id"])["id"] == row["id"]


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
