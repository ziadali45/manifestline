"""Catalogue declarations: finance_ops."""

from manifestline.declarations import declare

BUDGET = declare(
    "budget",
    "draft,approved,closed",
    "period_label:text:r area_name:text:r amount_cents:cents:r",
)
COST_CENTRE = declare(
    "cost_centre",
    "active,closed",
    "code:text:r name:text:r manager:text",
)
ACCRUAL = declare(
    "accrual",
    "draft,posted,reversed,settled",
    "reference:text:r amount_cents:cents:r period_label:text:r",
)
PROVISION = declare(
    "provision",
    "draft,recognised,released,settled",
    "reference:text:r amount_cents:cents:r reason:text",
)
WRITE_OFF = declare(
    "write_off",
    "requested,approved,posted,rejected",
    "invoice:ref:invoice amount_cents:cents:r reason:text",
    transitions=(("requested", "approved"), ("requested", "rejected"), ("approved", "posted")),
)
BANK_ACCOUNT = declare(
    "bank_account",
    "active,closed",
    "code:text:r bank_name:text:r currency:text:r",
)
BANK_RECONCILIATION = declare(
    "bank_reconciliation",
    "draft,reconciled,disputed,closed",
    "bank_account:ref:bank_account:r period_label:text:r difference_cents:cents",
)
CASH_FORECAST = declare(
    "cash_forecast",
    "draft,published,superseded",
    "period_label:text:r inflow_cents:cents outflow_cents:cents",
)

ENTITIES = (
    BUDGET,
    COST_CENTRE,
    ACCRUAL,
    PROVISION,
    WRITE_OFF,
    BANK_ACCOUNT,
    BANK_RECONCILIATION,
    CASH_FORECAST,
)
