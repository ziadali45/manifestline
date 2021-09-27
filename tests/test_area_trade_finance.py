"""Outcome tests for the trade_finance catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_letter_of_credit_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "letter_of_credit")


def test_letter_of_credit_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "letter_of_credit")


def test_lc_amendment_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "lc_amendment")


def test_lc_amendment_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "lc_amendment")


def test_bill_of_exchange_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "bill_of_exchange")


def test_bill_of_exchange_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "bill_of_exchange")


def test_documentary_collection_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "documentary_collection")


def test_documentary_collection_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "documentary_collection")


def test_trade_loan_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "trade_loan")


def test_trade_loan_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "trade_loan")


def test_bank_guarantee_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "bank_guarantee")


def test_bank_guarantee_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "bank_guarantee")


def test_escrow_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "escrow_record")


def test_escrow_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "escrow_record")


def test_payment_term_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "payment_term")


def test_payment_term_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "payment_term")
