"""Outcome tests for the charges catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_charge_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge",
        {"kind": "freight", "amount_cents": 123400, "cost_cents": 123400},
        invalid="invoiced",
        valid="approved",
    )


def test_charge_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge_line",
        {"description": "description value", "amount_cents": 123400, "quantity": 7},
        invalid="open",
        valid="closed",
    )


def test_invoice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice",
        {
            "number": "INVOICE-D1",
            "issued_on": "2027-04-01",
            "due_on": "2027-04-01",
            "total_cents": 123400,
            "paid_cents": 123400,
        },
        invalid="part_paid",
        valid="issued",
        duplicate=True,
    )


def test_invoice_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice_line",
        {"description": "description value", "amount_cents": 123400},
        invalid="open",
        valid="closed",
    )


def test_payment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "payment",
        {
            "amount_cents": 123400,
            "paid_on": "2027-04-01",
            "method": "bank_transfer",
            "reference": "PAYMENT-D1",
        },
        invalid="bounced",
        valid="cleared",
        duplicate=True,
    )


def test_credit_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "credit_note",
        {
            "number": "CREDIT_NOTE-D1",
            "amount_cents": 123400,
            "reason": "reason value",
            "issued_on": "2027-04-01",
        },
        invalid="applied",
        valid="issued",
        duplicate=True,
    )


def test_disbursement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "disbursement",
        {"payee": "payee value", "amount_cents": 123400, "paid_on": "2027-04-01"},
        invalid="recovered",
        valid="paid",
    )


def test_exchange_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exchange_rate",
        {
            "currency": "currency value",
            "rate_bp": 250,
            "effective_on": "2027-04-01",
            "source": "source value",
        },
        invalid="active",
        valid="superseded",
    )
