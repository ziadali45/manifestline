"""Catalogue declarations: trade_finance."""

from manifestline.declarations import declare

LETTER_OF_CREDIT = declare(
    "trade_finance",
    "letter_of_credit",
    "draft,issued,amended,drawn,expired",
    "number:text:r applicant:text:r beneficiary:text:r amount_cents:cents:r "
    "expiry_on:date issuing_bank:text",
)
LC_AMENDMENT = declare(
    "trade_finance",
    "lc_amendment",
    "requested,accepted,rejected,applied",
    "letter_of_credit:ref:letter_of_credit:r change:text:r fee_cents:cents",
)
BILL_OF_EXCHANGE = declare(
    "trade_finance",
    "bill_of_exchange",
    "draft,accepted,paid,dishonoured",
    "number:text:r drawer:text:r drawee:text:r amount_cents:cents:r due_on:date",
)
DOCUMENTARY_COLLECTION = declare(
    "trade_finance",
    "documentary_collection",
    "open,presented,paid,returned",
    "reference:text:r shipment:ref:shipment amount_cents:cents presented_on:date",
)
TRADE_LOAN = declare(
    "trade_finance",
    "trade_loan",
    "applied,approved,disbursed,repaid,defaulted",
    "reference:text:r borrower:text:r principal_cents:cents:r rate_bp:bp due_on:date",
)
BANK_GUARANTEE = declare(
    "trade_finance",
    "bank_guarantee",
    "draft,issued,called,expired,released",
    "number:text:r beneficiary:text:r amount_cents:cents:r expiry_on:date",
)
ESCROW_RECORD = declare(
    "trade_finance",
    "escrow_record",
    "open,funded,released,closed",
    "reference:text:r amount_cents:cents:r holder:text released_on:date",
)
PAYMENT_TERM = declare(
    "trade_finance",
    "payment_term",
    "active,retired",
    "code:text:r label:text:r days:count:r discount_bp:bp",
)

ENTITIES = (
    LETTER_OF_CREDIT,
    LC_AMENDMENT,
    BILL_OF_EXCHANGE,
    DOCUMENTARY_COLLECTION,
    TRADE_LOAN,
    BANK_GUARANTEE,
    ESCROW_RECORD,
    PAYMENT_TERM,
)
