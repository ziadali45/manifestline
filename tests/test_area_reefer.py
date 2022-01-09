"""Outcome tests for the reefer catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_reefer import (
    reefer_freight_by_commodity,
    reefer_incident_costs,
    reefer_pipeline,
)


def test_reefer_booking_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "reefer_booking",
        reference="RB-100",
        commodity="frozen peas",
        setpoint_celsius="-18.0",
        ventilation_cbm_per_hour=0,
        humidity_bp=8500,
        freight_cents=420000,
        load_on="2027-03-01",
    )
    assert row["state"] == "requested"
    assert row["reference"] == "RB-100"
    assert row["commodity"] == "frozen peas"
    assert row["setpoint_celsius"] == "-18.0"
    assert row["ventilation_cbm_per_hour"] == 0
    assert row["humidity_bp"] == 8500
    assert row["freight_cents"] == 420000
    assert row["load_on"] == "2027-03-01"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "reefer_booking", row["id"], "delivered")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "reefer_booking",
            reference="RB-100",
            commodity="frozen peas",
            setpoint_celsius="-18.0",
            ventilation_cbm_per_hour=0,
            humidity_bp=8500,
            freight_cents=420000,
            load_on="2027-03-01",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "reefer_booking", row["id"], "confirmed")
    assert moved["state"] == "confirmed"
    assert engine.get(ACTOR, "reefer_booking", row["id"])["id"] == row["id"]


def test_temperature_log_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "temperature_log",
        recorded_on="2027-03-02",
        supply_celsius="-18.4",
        return_celsius="-17.9",
        deviation_tenths=4,
        probe_count=3,
    )
    assert row["state"] == "recorded"
    assert row["recorded_on"] == "2027-03-02"
    assert row["supply_celsius"] == "-18.4"
    assert row["return_celsius"] == "-17.9"
    assert row["deviation_tenths"] == 4
    assert row["probe_count"] == 3
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "temperature_log", row["id"], "closed")
    assert caught.value.code == "invalid_transition"
    moved = engine.transition(ACTOR, "temperature_log", row["id"], "reviewed")
    assert moved["state"] == "reviewed"
    assert engine.get(ACTOR, "temperature_log", row["id"])["id"] == row["id"]


def test_precool_record_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "precool_record",
        code="PC-7",
        target_celsius="-20.0",
        started_on="2027-02-28",
        duration_minutes=180,
        energy_kwh=96,
        cost_cents=14500,
    )
    assert row["state"] == "scheduled"
    assert row["code"] == "PC-7"
    assert row["target_celsius"] == "-20.0"
    assert row["started_on"] == "2027-02-28"
    assert row["duration_minutes"] == 180
    assert row["energy_kwh"] == 96
    assert row["cost_cents"] == 14500
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "precool_record", row["id"], "failed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "precool_record",
            code="PC-7",
            target_celsius="-20.0",
            started_on="2027-02-28",
            duration_minutes=180,
            energy_kwh=96,
            cost_cents=14500,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "precool_record", row["id"], "cooling")
    assert moved["state"] == "cooling"
    assert engine.get(ACTOR, "precool_record", row["id"])["id"] == row["id"]


def test_reefer_alarm_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "reefer_alarm",
        code="AL-31",
        alarm_type="high_temp",
        severity="major",
        raised_on="2027-03-03",
        response_minutes=42,
        repair_cents=38000,
    )
    assert row["state"] == "raised"
    assert row["code"] == "AL-31"
    assert row["alarm_type"] == "high_temp"
    assert row["severity"] == "major"
    assert row["raised_on"] == "2027-03-03"
    assert row["response_minutes"] == 42
    assert row["repair_cents"] == 38000
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "reefer_alarm", row["id"], "cleared")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "reefer_alarm",
            code="AL-31",
            alarm_type="high_temp",
            severity="major",
            raised_on="2027-03-03",
            response_minutes=42,
            repair_cents=38000,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "reefer_alarm", row["id"], "acknowledged")
    assert moved["state"] == "acknowledged"
    assert engine.get(ACTOR, "reefer_alarm", row["id"])["id"] == row["id"]


def test_setpoint_change_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "setpoint_change",
        reference="SPC-9",
        old_setpoint_celsius="-18.0",
        new_setpoint_celsius="-16.0",
        reason="customer instruction",
        requested_on="2027-03-04",
        handling_cents=2500,
    )
    assert row["state"] == "requested"
    assert row["reference"] == "SPC-9"
    assert row["old_setpoint_celsius"] == "-18.0"
    assert row["new_setpoint_celsius"] == "-16.0"
    assert row["reason"] == "customer instruction"
    assert row["requested_on"] == "2027-03-04"
    assert row["handling_cents"] == 2500
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "setpoint_change", row["id"], "applied")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "setpoint_change",
            reference="SPC-9",
            old_setpoint_celsius="-18.0",
            new_setpoint_celsius="-16.0",
            reason="customer instruction",
            requested_on="2027-03-04",
            handling_cents=2500,
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "setpoint_change", row["id"], "approved")
    assert moved["state"] == "approved"
    assert engine.get(ACTOR, "setpoint_change", row["id"])["id"] == row["id"]


def test_cold_chain_breach_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "cold_chain_breach",
        reference="CCB-4",
        excursion_minutes=95,
        max_deviation_tenths=38,
        affected_pallets=6,
        cargo_value_cents=1250000,
        detected_on="2027-03-05",
    )
    assert row["state"] == "detected"
    assert row["reference"] == "CCB-4"
    assert row["excursion_minutes"] == 95
    assert row["max_deviation_tenths"] == 38
    assert row["affected_pallets"] == 6
    assert row["cargo_value_cents"] == 1250000
    assert row["detected_on"] == "2027-03-05"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "cold_chain_breach", row["id"], "closed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "cold_chain_breach",
            reference="CCB-4",
            excursion_minutes=95,
            max_deviation_tenths=38,
            affected_pallets=6,
            cargo_value_cents=1250000,
            detected_on="2027-03-05",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "cold_chain_breach", row["id"], "investigating")
    assert moved["state"] == "investigating"
    assert engine.get(ACTOR, "cold_chain_breach", row["id"])["id"] == row["id"]


def test_reefer_inspection_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "reefer_inspection",
        code="RI-12",
        inspected_on="2027-02-25",
        inspector="M. Haddad",
        defect_count=0,
        fee_cents=9000,
        next_due_on="2027-08-25",
    )
    assert row["state"] == "scheduled"
    assert row["code"] == "RI-12"
    assert row["inspected_on"] == "2027-02-25"
    assert row["inspector"] == "M. Haddad"
    assert row["defect_count"] == 0
    assert row["fee_cents"] == 9000
    assert row["next_due_on"] == "2027-08-25"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "reefer_inspection", row["id"], "rectified")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "reefer_inspection",
            code="RI-12",
            inspected_on="2027-02-25",
            inspector="M. Haddad",
            defect_count=0,
            fee_cents=9000,
            next_due_on="2027-08-25",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "reefer_inspection", row["id"], "passed")
    assert moved["state"] == "passed"
    assert engine.get(ACTOR, "reefer_inspection", row["id"])["id"] == row["id"]


def test_genset_assignment_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "genset_assignment",
        code="GS-55",
        genset_serial="GEN-8841",
        fuel_litres=320,
        hire_cents=65000,
        mounted_on="2027-03-01",
    )
    assert row["state"] == "reserved"
    assert row["code"] == "GS-55"
    assert row["genset_serial"] == "GEN-8841"
    assert row["fuel_litres"] == 320
    assert row["hire_cents"] == 65000
    assert row["mounted_on"] == "2027-03-01"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "genset_assignment", row["id"], "returned")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError) as duplicate:
        make(
            engine,
            "genset_assignment",
            code="GS-55",
            genset_serial="GEN-8841",
            fuel_litres=320,
            hire_cents=65000,
            mounted_on="2027-03-01",
        )
    assert duplicate.value.code == "unique_violation"
    moved = engine.transition(ACTOR, "genset_assignment", row["id"], "mounted")
    assert moved["state"] == "mounted"
    assert engine.get(ACTOR, "genset_assignment", row["id"])["id"] == row["id"]


def test_reefer_reports_exact(engine: Engine) -> None:
    booking = make(
        engine,
        "reefer_booking",
        reference="RB-R1",
        commodity="frozen peas",
        setpoint_celsius="-18.0",
        freight_cents=420000,
    )
    cancelled = make(
        engine,
        "reefer_booking",
        reference="RB-R2",
        commodity="citrus",
        setpoint_celsius="4.0",
        freight_cents=100000,
    )
    engine.transition(ACTOR, "reefer_booking", cancelled["id"], "cancelled")
    alarm = make(
        engine,
        "reefer_alarm",
        reefer_booking=booking["id"],
        code="AL-R1",
        alarm_type="high_temp",
        severity="major",
        response_minutes=42,
        repair_cents=38000,
    )
    engine.transition(ACTOR, "reefer_alarm", alarm["id"], "acknowledged")
    engine.transition(ACTOR, "reefer_alarm", alarm["id"], "cleared")
    make(
        engine,
        "cold_chain_breach",
        reefer_booking=booking["id"],
        reference="CCB-R1",
        excursion_minutes=95,
        cargo_value_cents=1250000,
    )
    assert reefer_pipeline(engine, ACTOR) == {
        "bookings_by_state": {"requested": 1, "cancelled": 1},
        "alarms_by_severity": {"major": 1},
        "breaches_by_state": {"detected": 1},
    }
    assert reefer_freight_by_commodity(engine, ACTOR) == {
        "freight_cents_by_commodity": {"frozen peas": 420000},
        "freight_total_cents": 520000,
        "freight_known": 2,
    }
    assert reefer_incident_costs(engine, ACTOR) == {
        "cleared_alarm_totals": {"repair_cents": 38000, "response_minutes": 42},
        "breach_value_cents_by_state": {"detected": 1250000},
    }
