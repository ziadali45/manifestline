"""End-to-end CLI scenario: quote to paid invoice."""

import json
from pathlib import Path

import pytest

from conftest import CONSIGNEE_ARGS, SHIPPER_ARGS, cli_create_args
from manifestline.cli import main


@pytest.fixture()
def db(tmp_path: Path) -> str:
    return str(tmp_path / "scenario.db")


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def test_quote_to_paid_invoice(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        (*SHIPPER_ARGS,),
        (*CONSIGNEE_ARGS,),
        (
            *cli_create_args(
                "rate_quote",
                reference="Q-1",
                shipper="shipper-000001",
                origin="EGALY",
                destination="DEHAM",
                mode="sea",
                total_cents="2400.00",
                valid_until="2099-01-01",
            ),
        ),
        ("entity", "transition", "rate_quote", "rate_quote-000001", "sent"),
        ("service", "accept-quote", "rate_quote-000001", "--today", "2026-12-27"),
        (
            *cli_create_args(
                "booking",
                reference="B-1",
                shipper="shipper-000001",
                consignee="consignee-000001",
                mode="sea",
                origin="EGALY",
                destination="DEHAM",
            ),
        ),
        ("service", "confirm-booking", "booking-000001"),
        (
            *cli_create_args(
                "shipment",
                reference="S-1",
                booking="booking-000001",
                shipper="shipper-000001",
                consignee="consignee-000001",
                mode="sea",
                origin="EGALY",
                destination="DEHAM",
            ),
        ),
        (
            *cli_create_args(
                "client_account", code="ACC-1", shipper="shipper-000001", currency="USD"
            ),
        ),
        (
            *cli_create_args(
                "invoice",
                number="INV-1",
                client_account="client_account-000001",
                due_on="2027-02-01",
            ),
        ),
        (
            *cli_create_args(
                "invoice_line",
                invoice="invoice-000001",
                description="Freight",
                amount_cents="2400.00",
            ),
        ),
        ("service", "issue-invoice", "invoice-000001"),
        (
            "service",
            "record-payment",
            "invoice-000001",
            "--amount",
            "2400.00",
            "--paid-on",
            "2027-01-20",
            "--method",
            "bank_transfer",
        ),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    capsys.readouterr()
    assert run(db, "--json", "entity", "get", "invoice", "invoice-000001") == 0
    invoice = json.loads(capsys.readouterr().out)
    assert invoice["state"] == "paid"
    assert invoice["total_cents"] == 240_000
    assert run(db, "check", "run", "all", "--today", "2026-12-27") == 0
    capsys.readouterr()
    assert run(db, "report", "run", "invoice-ageing") == 0
    ageing = json.loads(capsys.readouterr().out)
    assert ageing["outstanding_cents"] == 0


def test_customs_scenario(db: str, capsys: pytest.CaptureFixture[str]) -> None:
    steps = [
        (*SHIPPER_ARGS,),
        (*CONSIGNEE_ARGS,),
        (
            *cli_create_args(
                "shipment",
                reference="S-1",
                shipper="shipper-000001",
                consignee="consignee-000001",
                mode="sea",
                origin="EGALY",
                destination="DEHAM",
            ),
        ),
        (*cli_create_args("customs_broker", code="BRK", name="Broker", licence_no="LIC-1"),),
        (
            *cli_create_args(
                "customs_declaration",
                reference="CD-1",
                shipment="shipment-000001",
                broker="customs_broker-000001",
                regime="export",
            ),
        ),
        (
            *cli_create_args(
                "declaration_line",
                customs_declaration="customs_declaration-000001",
                tariff_code="0901",
                description="Coffee",
                value_cents="10000.00",
                duty_bp="5",
            ),
        ),
        ("entity", "transition", "customs_declaration", "customs_declaration-000001", "submitted"),
        ("service", "assess-duty", "customs_declaration-000001"),
    ]
    for args in steps:
        assert run(db, *args) == 0, args
    out = capsys.readouterr().out
    assert "duty_cents: 50000" in out
    assert run(db, "report", "run", "duty-collected") == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["duty"] == "500.00"
    assert payload["vat"] == "2100.00"
