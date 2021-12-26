"""CLI depth: detention, landed cost, dunning and forecast services."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from conftest import CONSIGNEE_ARGS, SHIPPER_ARGS, cli_create_args
from manifestline.cli import main


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "cli.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def seed_shipment(db: str) -> None:
    run(db, *SHIPPER_ARGS)
    run(db, *CONSIGNEE_ARGS)
    run(
        db,
        *cli_create_args(
            "shipment",
            reference="S-1",
            shipper="shipper-000001",
            consignee="consignee-000001",
            mode="sea",
            origin="EGALY",
            destination="DEHAM",
            eta="2027-01-01",
        ),
    )


def test_detention_position_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    seed_shipment(db)
    run(
        db,
        *cli_create_args(
            "container", number="MSKU0000001", equipment_type="40gp", shipment="shipment-000001"
        ),
    )
    capsys.readouterr()
    assert (
        run(
            db,
            "--json",
            "service",
            "detention-position",
            "shipment-000001",
            "--today",
            "2027-01-18",
            "--free-days",
            "7",
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["chargeable_days"] == 10
    assert payload["charge_cents"] == 90_000


def test_landed_cost_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    seed_shipment(db)
    run(
        db,
        *cli_create_args("customs_broker", code="BRK", name="Broker Co", licence_no="LIC-1"),
    )
    run(
        db,
        *cli_create_args(
            "customs_declaration",
            reference="CD-1",
            shipment="shipment-000001",
            broker="customs_broker-000001",
            regime="import",
            customs_value_cents="10000.00",
        ),
    )
    run(
        db,
        *cli_create_args(
            "declaration_line",
            customs_declaration="customs_declaration-000001",
            tariff_code="8471",
            description="Computers",
            value_cents="10000.00",
            duty_bp="5",
        ),
    )
    capsys.readouterr()
    assert run(db, "--json", "service", "landed-cost", "customs_declaration-000001") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["duty_cents"] == 50_000
    assert payload["landed_cents"] == 1_050_000


def test_dunning_and_forecast_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    seed_shipment(db)
    run(
        db,
        *cli_create_args(
            "milestone",
            shipment="shipment-000001",
            kind="arrived",
            expected_on="2027-01-20",
        ),
    )
    capsys.readouterr()
    assert run(db, "--json", "service", "dunning-ladder", "--today", "2027-03-20") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["stages"]["final_notice"]["invoices"] == 0
    assert (
        run(
            db,
            "--json",
            "service",
            "milestone-forecast",
            "--today",
            "2027-01-15",
            "--horizon-days",
            "14",
        )
        == 0
    )
    payload = json.loads(capsys.readouterr().out)
    assert payload["due_by_kind"] == {"arrived": 1}


def test_depth_reports_and_checks_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    seed_shipment(db)
    capsys.readouterr()
    for report in ("detention-book", "dunning-book", "lane-book", "charge-mix-book"):
        assert run(db, "report", "run", report) == 0
        json.loads(capsys.readouterr().out)
    assert run(db, "check", "run", "containers-discharged", "--today", "2027-01-15") == 0
    assert "clean" in capsys.readouterr().out
    assert (
        run(
            db,
            "calc",
            "run",
            "demurrage-tiered",
            "--set",
            "days_used=10",
            "--set",
            "free_days=7",
            "--set",
            "containers=2",
        )
        == 0
    )
    assert capsys.readouterr().out.strip() == "45000"
