"""Outcome tests for the trade_finance catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_letter_of_credit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "letter_of_credit",
        {
            "number": "LETTER_OF_CREDIT-D1",
            "applicant": "applicant value",
            "beneficiary": "beneficiary value",
            "amount_cents": 123400,
            "expiry_on": "2027-04-01",
            "issuing_bank": "issuing_bank value",
        },
        invalid="amended",
        valid="issued",
        duplicate=True,
    )


def test_lc_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "lc_amendment",
        {"change": "change value", "fee_cents": 123400},
        invalid="rejected",
        valid="accepted",
    )


def test_bill_of_exchange_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bill_of_exchange",
        {
            "number": "BILL_OF_EXCHANGE-D1",
            "drawer": "drawer value",
            "drawee": "drawee value",
            "amount_cents": 123400,
            "due_on": "2027-04-01",
        },
        invalid="paid",
        valid="accepted",
        duplicate=True,
    )


def test_documentary_collection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "documentary_collection",
        {
            "reference": "DOCUMENTARY_COLLECTION-D1",
            "amount_cents": 123400,
            "presented_on": "2027-04-01",
        },
        invalid="paid",
        valid="presented",
        duplicate=True,
    )


def test_trade_loan_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "trade_loan",
        {
            "reference": "TRADE_LOAN-D1",
            "borrower": "borrower value",
            "principal_cents": 123400,
            "rate_bp": 250,
            "due_on": "2027-04-01",
        },
        invalid="disbursed",
        valid="approved",
        duplicate=True,
    )


def test_bank_guarantee_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "bank_guarantee",
        {
            "number": "BANK_GUARANTEE-D1",
            "beneficiary": "beneficiary value",
            "amount_cents": 123400,
            "expiry_on": "2027-04-01",
        },
        invalid="called",
        valid="issued",
        duplicate=True,
    )


def test_escrow_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "escrow_record",
        {
            "reference": "ESCROW_RECORD-D1",
            "amount_cents": 123400,
            "holder": "holder value",
            "released_on": "2027-04-01",
        },
        invalid="released",
        valid="funded",
        duplicate=True,
    )


def test_payment_term_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "payment_term",
        {"code": "PAYMENT_TERM-D1", "label": "label value", "days": 7, "discount_bp": 250},
        invalid="active",
        valid="retired",
        duplicate=True,
    )
