"""Catalogue declarations: charges."""

from manifestline.declarations import declare

CHARGE = declare(
    "charges",
    "charge",
    "draft,approved,invoiced,waived",
    "shipment:ref:shipment:r "
    "kind:enum:freight|handling|customs|haulage|documentation|insurance|other:r "
    "amount_cents:cents:r cost_cents:cents",
    transitions=(
        ("draft", "approved"),
        ("draft", "waived"),
        ("approved", "invoiced"),
        ("approved", "waived"),
    ),
)
CHARGE_LINE = declare(
    "charges",
    "charge_line",
    "open,closed",
    "charge:ref:charge:r description:text:r amount_cents:cents:r quantity:count",
)
INVOICE = declare(
    "charges",
    "invoice",
    "draft,issued,part_paid,paid,overdue,void",
    "number:text:r client_account:ref:client_account:r issued_on:date due_on:date "
    "total_cents:cents paid_cents:cents",
    transitions=(
        ("draft", "issued"),
        ("draft", "void"),
        ("issued", "part_paid"),
        ("issued", "paid"),
        ("issued", "overdue"),
        ("issued", "void"),
        ("part_paid", "paid"),
        ("part_paid", "overdue"),
        ("overdue", "part_paid"),
        ("overdue", "paid"),
    ),
)
INVOICE_LINE = declare(
    "charges",
    "invoice_line",
    "open,closed",
    "invoice:ref:invoice:r description:text:r amount_cents:cents:r charge:ref:charge",
)
PAYMENT = declare(
    "charges",
    "payment",
    "recorded,cleared,bounced,refunded",
    "invoice:ref:invoice:r amount_cents:cents:r paid_on:date "
    "method:enum:bank_transfer|card|cash|cheque reference:text",
)
CREDIT_NOTE = declare(
    "charges",
    "credit_note",
    "draft,issued,applied,void",
    "number:text:r invoice:ref:invoice:r amount_cents:cents:r reason:text issued_on:date",
)
DISBURSEMENT = declare(
    "charges",
    "disbursement",
    "requested,paid,recovered,written_off",
    "shipment:ref:shipment:r payee:text:r amount_cents:cents:r paid_on:date",
)
EXCHANGE_RATE = declare(
    "charges",
    "exchange_rate",
    "active,superseded",
    "currency:text:r rate_bp:bp:r effective_on:date:r source:text",
)

ENTITIES = (
    CHARGE,
    CHARGE_LINE,
    INVOICE,
    INVOICE_LINE,
    PAYMENT,
    CREDIT_NOTE,
    DISBURSEMENT,
    EXCHANGE_RATE,
)
