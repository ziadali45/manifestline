"""Outcome tests for the charges catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_charge_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge",
        {"kind": "freight", "amount_cents": 113700, "cost_cents": 113700},
        invalid="invoiced",
        valid="approved",
    )


def test_charge_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge_line",
        {"description": "charge_line description", "amount_cents": 127400, "quantity": 5},
        invalid="open",
        valid="closed",
    )


def test_invoice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice",
        {
            "number": "INVOICE-D1",
            "issued_on": "2027-04-03",
            "due_on": "2027-04-03",
            "total_cents": 141100,
            "paid_cents": 141100,
        },
        invalid="part_paid",
        valid="issued",
        duplicate=True,
    )


def test_invoice_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice_line",
        {"description": "invoice_line description", "amount_cents": 154800},
        invalid="open",
        valid="closed",
    )


def test_payment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "payment",
        {
            "amount_cents": 168500,
            "paid_on": "2027-04-05",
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
            "amount_cents": 182200,
            "reason": "credit_note reason",
            "issued_on": "2027-04-06",
        },
        invalid="applied",
        valid="issued",
        duplicate=True,
    )


def test_disbursement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "disbursement",
        {"payee": "disbursement payee", "amount_cents": 195900, "paid_on": "2027-04-07"},
        invalid="recovered",
        valid="paid",
    )


def test_exchange_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exchange_rate",
        {
            "currency": "exchange_rate currency",
            "rate_bp": 396,
            "effective_on": "2027-04-08",
            "source": "exchange_rate source",
        },
        invalid="active",
        valid="superseded",
    )
