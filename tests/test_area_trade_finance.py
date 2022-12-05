"""Outcome tests for the trade_finance catalogue area."""


def test_letter_of_credit_behaviour(behaviour) -> None:
    behaviour(
        "letter_of_credit",
        "amended>issued",
        number="LETTER_OF_CREDIT-D1",
        applicant="letter_of_credit applicant",
        beneficiary="letter_of_credit beneficiary",
        amount_cents=113700,
        expiry_on="2027-04-01",
        issuing_bank="letter_of_credit issuing_bank",
    )


def test_lc_amendment_behaviour(behaviour) -> None:
    behaviour("lc_amendment", "rejected>accepted", change="lc_amendment change", fee_cents=127400)


def test_bill_of_exchange_behaviour(behaviour) -> None:
    behaviour(
        "bill_of_exchange",
        "paid>accepted",
        number="BILL_OF_EXCHANGE-D1",
        drawer="bill_of_exchange drawer",
        drawee="bill_of_exchange drawee",
        amount_cents=141100,
        due_on="2027-04-03",
    )


def test_documentary_collection_behaviour(behaviour) -> None:
    behaviour(
        "documentary_collection",
        "paid>presented",
        reference="DOCUMENTARY_COLLECTION-D1",
        amount_cents=154800,
        presented_on="2027-04-04",
    )


def test_trade_loan_behaviour(behaviour) -> None:
    behaviour(
        "trade_loan",
        "disbursed>approved",
        reference="TRADE_LOAN-D1",
        borrower="trade_loan borrower",
        principal_cents=168500,
        rate_bp=285,
        due_on="2027-04-05",
    )


def test_bank_guarantee_behaviour(behaviour) -> None:
    behaviour(
        "bank_guarantee",
        "called>issued",
        number="BANK_GUARANTEE-D1",
        beneficiary="bank_guarantee beneficiary",
        amount_cents=182200,
        expiry_on="2027-04-06",
    )


def test_escrow_record_behaviour(behaviour) -> None:
    behaviour(
        "escrow_record",
        "released>funded",
        reference="ESCROW_RECORD-D1",
        amount_cents=195900,
        holder="escrow_record holder",
        released_on="2027-04-07",
    )


def test_payment_term_behaviour(behaviour) -> None:
    behaviour(
        "payment_term",
        "active>retired",
        code="PAYMENT_TERM-D1",
        label="payment_term label",
        days=11,
        discount_bp=396,
    )
