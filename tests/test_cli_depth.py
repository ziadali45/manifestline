"""CLI depth: import/export, backup, portal, depth services."""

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


def _seed_shipper(db: str) -> None:
    run(
        db,
        *SHIPPER_ARGS,
    )


def test_export_import_round_trip(
    db: str, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _seed_shipper(db)
    capsys.readouterr()
    assert run(db, "export", "shipper") == 0
    exported = json.loads(capsys.readouterr().out)
    assert exported["records"][0]["code"] == "ACME"
    import_file = tmp_path / "import.json"
    import_file.write_text(
        json.dumps(
            {
                "records": [
                    {"code": "NEW1", "name": "New Co", "country": "DE"},
                    {"code": "BAD", "name": "Missing country"},
                ]
            }
        ),
        encoding="utf-8",
    )
    assert run(db, "import", "shipper", str(import_file)) == 1  # partial
    result = json.loads(capsys.readouterr().out)
    assert len(result["landed"]) == 1
    assert result["quarantined"][0]["code"] == "schema_violation"


def test_backup_restore_cli(db: str, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _seed_shipper(db)
    capsys.readouterr()
    backup_path = str(tmp_path / "backup.db")
    assert run(db, "backup", "create", backup_path) == 0
    assert "backup created" in capsys.readouterr().out
    assert run(db, "backup", "restore", backup_path) == 0
    assert "restored" in capsys.readouterr().out
    assert run(db, "entity", "list", "shipper") == 0
    assert "ACME" in capsys.readouterr().out


def test_portal_export_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    _seed_shipper(db)
    run(
        db,
        *cli_create_args("client_account", code="ACC-1", shipper="shipper-000001", currency="USD"),
    )
    capsys.readouterr()
    assert run(db, "portal", "export", "client_account-000001") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["client_account"]["code"] == "ACC-1"
    assert payload["shipments"] == []


def test_depth_services_cli(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    run(
        db,
        *cli_create_args(
            "insurance_policy",
            number="POL-1",
            insurer="Example Insurance",
            declared_cents="10000.00",
        ),
    )
    run(db, "entity", "transition", "insurance_policy", "insurance_policy-000001", "active")
    capsys.readouterr()
    assert (
        run(
            db,
            "service",
            "file-claim",
            "insurance_policy-000001",
            "--amount",
            "4000.00",
            "--incident",
            "Water damage",
            "--reported-on",
            "2027-01-10",
        )
        == 0
    )
    assert "reported" in capsys.readouterr().out
    run(
        db,
        *SHIPPER_ARGS,
    )
    run(
        db,
        *CONSIGNEE_ARGS,
    )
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
        ),
    )
    capsys.readouterr()
    assert (
        run(
            db,
            "service",
            "record-emissions",
            "shipment-000001",
            "--co2-grams",
            "50000000",
            "--method",
            "carrier",
            "--recorded-on",
            "2027-01-20",
        )
        == 0
    )
    assert "recorded" in capsys.readouterr().out
