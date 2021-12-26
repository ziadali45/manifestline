"""End-to-end CLI scenario: insurance, finance, digital, sweeps, search."""

import json
from pathlib import Path

import pytest

from conftest import SHIPPER_ARGS, cli_create_args
from manifestline.cli import main


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "scenario2.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def test_insurance_and_finance_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        (
            *cli_create_args(
                "insurance_policy",
                number="POL-1",
                insurer="Example Insurance",
                declared_cents="10000.00",
                premium_cents="30.00",
            ),
        ),
        ("entity", "transition", "insurance_policy", "insurance_policy-000001", "active"),
        (
            "service",
            "file-claim",
            "insurance_policy-000001",
            "--amount",
            "4000.00",
            "--incident",
            "Water damage",
            "--reported-on",
            "2027-01-10",
        ),
        ("entity", "transition", "insurance_claim", "insurance_claim-000001", "assessed"),
        (
            "entity",
            "create",
            "claim_assessment",
            "--set",
            "insurance_claim=insurance_claim-000001",
            "--set",
            "assessed_cents=3800.00",
        ),
        ("service", "approve-claim", "insurance_claim-000001"),
        (
            *cli_create_args(
                "letter_of_credit",
                number="LC-1",
                applicant="Buyer GmbH",
                beneficiary="Acme",
                amount_cents="5000.00",
                expiry_on="2027-06-01",
            ),
        ),
        ("entity", "transition", "letter_of_credit", "letter_of_credit-000001", "issued"),
        ("service", "draw-letter-of-credit", "letter_of_credit-000001", "--today", "2027-01-15"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    assert run(db, "report", "run", "claims-pipeline") == 0
    pipeline = json.loads(capsys.readouterr().out)
    assert pipeline["by_state"] == {"approved": 1}
    assert run(db, "report", "run", "trade-finance-book") == 0
    book = json.loads(capsys.readouterr().out)
    assert book["letters_of_credit_by_state"] == {"drawn": 1}


def test_digital_sweep_search_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        (*cli_create_args("integration", code="EDI-1", partner="Example Line", protocol="edi"),),
        ("entity", "transition", "integration", "integration-000001", "active"),
        (
            "service",
            "record-sync-run",
            "integration-000001",
            "--records",
            "100",
            "--errors",
            "2",
            "--started-on",
            "2027-01-15",
        ),
        (*SHIPPER_ARGS,),
        (
            *cli_create_args(
                "rate_quote",
                reference="Q-OLD",
                shipper="shipper-000001",
                origin="EGALY",
                destination="DEHAM",
                mode="sea",
                valid_until="2027-01-01",
            ),
        ),
        ("entity", "transition", "rate_quote", "rate_quote-000001", "sent"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    assert run(db, "sweep", "--today", "2027-02-15") == 0
    swept = json.loads(capsys.readouterr().out)
    assert swept["expired_quotes"] == ["rate_quote-000001"]
    assert run(db, "search", "EGALY") == 0
    found = json.loads(capsys.readouterr().out)
    assert found["total"] >= 1
    assert run(db, "search", "no-such-thing") == 1
    capsys.readouterr()
    assert run(db, "analytics", "quote-win-rate") == 0
    win = json.loads(capsys.readouterr().out)
    assert win["by_state"] == {"expired": 1}
    assert run(db, "report", "run", "digital-health") == 0
    health = json.loads(capsys.readouterr().out)
    assert health["sync_records"] == 100
    assert health["sync_errors"] == 2
