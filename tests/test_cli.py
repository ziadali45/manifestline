"""CLI behaviour through the real entry point: text, JSON, exit codes."""

import json
from pathlib import Path

import pytest

from conftest import EXPECTED_ENTITIES, SHIPPER_ARGS, cli_create_args
from manifestline.cli import main


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "cli.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def test_init_health_catalog(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(db, "init") == 0
    assert run(db, "health") == 0
    out = capsys.readouterr().out
    assert "status: ok" in out
    assert run(db, "--json", "health") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["entities"] == EXPECTED_ENTITIES
    assert run(db, "catalog") == 0
    assert "shipper" in capsys.readouterr().out
    assert run(db, "metrics") == 0
    assert "manifestline_records" in capsys.readouterr().out


def test_entity_flow(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert (
        run(
            db,
            *SHIPPER_ARGS,
            "--set",
            "credit_limit_cents=5000.00",
        )
        == 0
    )
    out = capsys.readouterr().out
    assert "credit_limit_cents: 500000" in out
    assert run(db, "--json", "entity", "get", "shipper", "shipper-000001") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["code"] == "ACME"
    assert run(db, "entity", "list", "shipper", "--table") == 0
    assert "shipper-000001" in capsys.readouterr().out
    assert run(db, "entity", "update", "shipper", "shipper-000001", "--set", "city=Alexandria") == 0
    assert "Alexandria" in capsys.readouterr().out
    assert run(db, "entity", "transition", "shipper", "shipper-000001", "suspended") == 0
    assert run(db, "entity", "get", "shipper", "shipper-999999") == 2
    assert "not_found" in capsys.readouterr().err


def test_report_check_calc(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(db, "report", "list") == 0
    assert "catalogue-summary" in capsys.readouterr().out
    assert run(db, "report", "run", "catalogue-summary") == 0
    assert json.loads(capsys.readouterr().out)["entities"] == EXPECTED_ENTITIES
    assert run(db, "check", "list") == 0
    capsys.readouterr()
    assert run(db, "check", "run", "all", "--today", "2027-01-15") == 0
    assert "clean" in capsys.readouterr().out
    assert run(db, "calc", "list") == 0
    capsys.readouterr()
    assert (
        run(
            db,
            "calc",
            "run",
            "duty",
            "--set",
            "customs_value_cents=1000000",
            "--set",
            "duty_bp=500",
        )
        == 0
    )
    assert capsys.readouterr().out.strip() == "50000"


def test_service_and_diary(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    run(
        db,
        *SHIPPER_ARGS,
    )
    run(
        db,
        *cli_create_args(
            "booking",
            reference="B-1",
            shipper="shipper-000001",
            mode="sea",
            origin="EGALY",
            destination="DEHAM",
            ready_on="2027-01-10",
        ),
    )
    capsys.readouterr()
    assert run(db, "service", "confirm-booking", "booking-000001") == 0
    assert "confirmed" in capsys.readouterr().out
    assert run(db, "diary", "--today", "2027-01-01") == 0
    assert "booking" in capsys.readouterr().out
    assert run(db, "audit", "--limit", "3") == 0
    assert "create" in capsys.readouterr().out


def test_bad_input_exit_two(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(db, "entity", "create", "shipper", "--set", "code") == 2
    assert run(db, "entity", "create", "nope") == 2
    assert (
        run(
            db,
            *cli_create_args(
                "shipper", code="X", name="N", country="EG", credit_limit_cents="1.234"
            ),
        )
        == 2
    )
    capsys.readouterr()
