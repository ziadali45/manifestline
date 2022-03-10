"""Outcome tests for the reefer catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_reefer import (
    reefer_freight_by_commodity,
    reefer_incident_costs,
    reefer_pipeline,
)


def test_reefer_booking_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "reefer_booking",
        {
            "reference": "RB-100",
            "commodity": "frozen peas",
            "setpoint_celsius": "-18.0",
            "ventilation_cbm_per_hour": 0,
            "humidity_bp": 8500,
            "freight_cents": 420000,
            "load_on": "2027-03-01",
        },
        invalid="delivered",
        valid="confirmed",
        duplicate=True,
    )


def test_temperature_log_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "temperature_log",
        {
            "recorded_on": "2027-03-02",
            "supply_celsius": "-18.4",
            "return_celsius": "-17.9",
            "deviation_tenths": 4,
            "probe_count": 3,
        },
        invalid="closed",
        valid="reviewed",
    )


def test_precool_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "precool_record",
        {
            "code": "PC-7",
            "target_celsius": "-20.0",
            "started_on": "2027-02-28",
            "duration_minutes": 180,
            "energy_kwh": 96,
            "cost_cents": 14500,
        },
        invalid="failed",
        valid="cooling",
        duplicate=True,
    )


def test_reefer_alarm_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "reefer_alarm",
        {
            "code": "AL-31",
            "alarm_type": "high_temp",
            "severity": "major",
            "raised_on": "2027-03-03",
            "response_minutes": 42,
            "repair_cents": 38000,
        },
        invalid="cleared",
        valid="acknowledged",
        duplicate=True,
    )


def test_setpoint_change_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "setpoint_change",
        {
            "reference": "SPC-9",
            "old_setpoint_celsius": "-18.0",
            "new_setpoint_celsius": "-16.0",
            "reason": "customer instruction",
            "requested_on": "2027-03-04",
            "handling_cents": 2500,
        },
        invalid="applied",
        valid="approved",
        duplicate=True,
    )


def test_cold_chain_breach_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "cold_chain_breach",
        {
            "reference": "CCB-4",
            "excursion_minutes": 95,
            "max_deviation_tenths": 38,
            "affected_pallets": 6,
            "cargo_value_cents": 1250000,
            "detected_on": "2027-03-05",
        },
        invalid="closed",
        valid="investigating",
        duplicate=True,
    )


def test_reefer_inspection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "reefer_inspection",
        {
            "code": "RI-12",
            "inspected_on": "2027-02-25",
            "inspector": "M. Haddad",
            "defect_count": 0,
            "fee_cents": 9000,
            "next_due_on": "2027-08-25",
        },
        invalid="rectified",
        valid="passed",
        duplicate=True,
    )


def test_genset_assignment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "genset_assignment",
        {
            "code": "GS-55",
            "genset_serial": "GEN-8841",
            "fuel_litres": 320,
            "hire_cents": 65000,
            "mounted_on": "2027-03-01",
        },
        invalid="returned",
        valid="mounted",
        duplicate=True,
    )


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
