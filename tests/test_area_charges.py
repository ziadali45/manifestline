"""Outcome tests for the charges catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_charge_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "charge")


def test_charge_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "charge")


def test_charge_line_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "charge_line")


def test_charge_line_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "charge_line")


def test_invoice_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "invoice")


def test_invoice_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "invoice")


def test_invoice_line_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "invoice_line")


def test_invoice_line_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "invoice_line")


def test_payment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "payment")


def test_payment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "payment")


def test_credit_note_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "credit_note")


def test_credit_note_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "credit_note")


def test_disbursement_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "disbursement")


def test_disbursement_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "disbursement")


def test_exchange_rate_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "exchange_rate")


def test_exchange_rate_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "exchange_rate")
