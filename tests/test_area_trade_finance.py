"""Outcome tests for the trade_finance catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "letter_of_credit",
        "amended>issued",
        {
            "number": "LETTER_OF_CREDIT-D1",
            "applicant": "letter_of_credit applicant",
            "beneficiary": "letter_of_credit beneficiary",
            "amount_cents": 113700,
            "expiry_on": "2027-04-01",
            "issuing_bank": "letter_of_credit issuing_bank",
        },
    ),
    ("lc_amendment", "rejected>accepted", {"change": "lc_amendment change", "fee_cents": 127400}),
    (
        "bill_of_exchange",
        "paid>accepted",
        {
            "number": "BILL_OF_EXCHANGE-D1",
            "drawer": "bill_of_exchange drawer",
            "drawee": "bill_of_exchange drawee",
            "amount_cents": 141100,
            "due_on": "2027-04-03",
        },
    ),
    (
        "documentary_collection",
        "paid>presented",
        {
            "reference": "DOCUMENTARY_COLLECTION-D1",
            "amount_cents": 154800,
            "presented_on": "2027-04-04",
        },
    ),
    (
        "trade_loan",
        "disbursed>approved",
        {
            "reference": "TRADE_LOAN-D1",
            "borrower": "trade_loan borrower",
            "principal_cents": 168500,
            "rate_bp": 285,
            "due_on": "2027-04-05",
        },
    ),
    (
        "bank_guarantee",
        "called>issued",
        {
            "number": "BANK_GUARANTEE-D1",
            "beneficiary": "bank_guarantee beneficiary",
            "amount_cents": 182200,
            "expiry_on": "2027-04-06",
        },
    ),
    (
        "escrow_record",
        "released>funded",
        {
            "reference": "ESCROW_RECORD-D1",
            "amount_cents": 195900,
            "holder": "escrow_record holder",
            "released_on": "2027-04-07",
        },
    ),
    (
        "payment_term",
        "active>retired",
        {"code": "PAYMENT_TERM-D1", "label": "payment_term label", "days": 11, "discount_bp": 396},
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_trade_finance_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
