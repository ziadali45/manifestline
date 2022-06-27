"""CLI scenarios over round-two areas: cold chain, air, audit, credit."""

import json
from pathlib import Path
from typing import Any

import pytest

from conftest import cli_create_args
from manifestline.cli import main


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "scenario.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def run_json(db: str, capsys: pytest.CaptureFixture[str], *args: str) -> Any:
    assert run(db, "--json", *args) == 0, args
    return json.loads(capsys.readouterr().out)


def test_cold_chain_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        cli_create_args(
            "reefer_booking",
            reference="RB-CLI-1",
            commodity="frozen peas",
            setpoint_celsius="-18.0",
            freight_cents="4200.00",
        ),
        cli_create_args(
            "temperature_log",
            reefer_booking="reefer_booking-000001",
            recorded_on="2027-03-02",
            supply_celsius="-18.4",
            deviation_tenths="4",
        ),
        cli_create_args(
            "reefer_alarm",
            reefer_booking="reefer_booking-000001",
            code="AL-CLI-1",
            alarm_type="high_temp",
            severity="major",
            repair_cents="380.00",
        ),
        ("entity", "transition", "reefer_booking", "reefer_booking-000001", "confirmed"),
        ("entity", "transition", "reefer_alarm", "reefer_alarm-000001", "escalated"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    pipeline = run_json(db, capsys, "report", "run", "reefer-pipeline")
    assert pipeline["bookings_by_state"] == {"confirmed": 1}
    assert pipeline["alarms_by_severity"] == {"major": 1}
    assert run(db, "check", "run", "reefer-alarms-escalated", "--today", "2027-03-15") == 1
    findings = json.loads(capsys.readouterr().out)
    assert findings[0]["entity"] == "reefer_alarm"
    energy = run_json(
        db,
        capsys,
        "calc",
        "run",
        "reefer-energy",
        "--set",
        "kwh=96",
        "--set",
        "rate_cents_per_kwh=18",
        "--set",
        "days=12",
    )
    assert energy == 20736 or energy["result"] == 20736


def test_air_cargo_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        cli_create_args(
            "air_waybill",
            number="157-CLI-1",
            origin_airport="CAI",
            destination_airport="FRA",
            pieces="40",
            chargeable_grams="160000",
            freight_cents="2550.00",
        ),
        ("entity", "transition", "air_waybill", "air_waybill-000001", "in_transit"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    waybill = run_json(db, capsys, "entity", "get", "air_waybill", "air_waybill-000001")
    assert waybill["state"] == "in_transit"
    assert waybill["freight_cents"] == 255000
    chargeable = run_json(
        db,
        capsys,
        "calc",
        "run",
        "air-chargeable-grams",
        "--set",
        "actual_grams=140000",
        "--set",
        "length_mm=1200",
        "--set",
        "width_mm=1000",
        "--set",
        "height_mm=800",
    )
    assert chargeable == 160000 or chargeable["result"] == 160000


def test_freight_audit_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        cli_create_args(
            "audit_case", reference="AUD-CLI-1", scope="ocean", period_start="2027-01-01"
        ),
        cli_create_args(
            "rate_discrepancy",
            reference="RD-CLI-1",
            audit_case="audit_case-000001",
            charge_kind="bunker",
            billed_cents="4120.00",
            contracted_cents="3800.00",
        ),
        ("entity", "transition", "audit_case", "audit_case-000001", "in_review"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    recovery = run_json(
        db,
        capsys,
        "calc",
        "run",
        "audit-recovery-bp",
        "--set",
        "recovered_cents=184500",
        "--set",
        "overcharged_cents=246000",
    )
    assert recovery == 7500 or recovery["result"] == 7500
    listed = run_json(db, capsys, "entity", "list", "audit_case")
    assert listed["records"][0]["state"] == "in_review"


def test_credit_control_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        cli_create_args("shipper", code="CLI-S", name="Shipper", country="EG"),
        cli_create_args("client_account", code="ACC-CLI", shipper="shipper-000001", currency="USD"),
        cli_create_args(
            "credit_hold",
            reference="CH-CLI-1",
            client_account="client_account-000001",
            reason="overdue_balance",
            held_cents="9000.00",
            review_on="2027-03-01",
        ),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    assert run(db, "check", "run", "credit-holds-past-review", "--today", "2027-03-15") == 1
    findings = json.loads(capsys.readouterr().out)
    assert "CH-CLI-1" in findings[0]["detail"]
    exposure = run_json(
        db,
        capsys,
        "calc",
        "run",
        "credit-exposure",
        "--set",
        "outstanding_cents=800000",
        "--set",
        "committed_cents=300000",
        "--set",
        "limit_cents=1000000",
    )
    assert exposure == 100000 or exposure["result"] == 100000
