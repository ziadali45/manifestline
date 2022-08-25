"""Outcome tests for the charges catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_charge_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge",
        "invoiced",
        "approved",
        kind="freight",
        amount_cents=113700,
        cost_cents=113700,
    )


def test_charge_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "charge_line",
        "open",
        "closed",
        description="charge_line description",
        amount_cents=127400,
        quantity=5,
    )


def test_invoice_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice",
        "part_paid",
        "issued",
        True,
        number="INVOICE-D1",
        issued_on="2027-04-03",
        due_on="2027-04-03",
        total_cents=141100,
        paid_cents=141100,
    )


def test_invoice_line_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "invoice_line",
        "open",
        "closed",
        description="invoice_line description",
        amount_cents=154800,
    )


def test_payment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "payment",
        "bounced",
        "cleared",
        True,
        amount_cents=168500,
        paid_on="2027-04-05",
        method="bank_transfer",
        reference="PAYMENT-D1",
    )


def test_credit_note_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "credit_note",
        "applied",
        "issued",
        True,
        number="CREDIT_NOTE-D1",
        amount_cents=182200,
        reason="credit_note reason",
        issued_on="2027-04-06",
    )


def test_disbursement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "disbursement",
        "recovered",
        "paid",
        payee="disbursement payee",
        amount_cents=195900,
        paid_on="2027-04-07",
    )


def test_exchange_rate_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exchange_rate",
        "active",
        "superseded",
        currency="exchange_rate currency",
        rate_bp=396,
        effective_on="2027-04-08",
        source="exchange_rate source",
    )
