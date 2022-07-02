"""Catalogue declarations: treasury_fx."""

from manifestline.declarations import declare

FX_DEAL = declare(
    "treasury_fx",
    "fx_deal",
    "quoted,booked,settled,cancelled",
    "reference:text:r deal_kind:enum:spot|forward|swap|option:r "
    "buy_currency:text:r sell_currency:text:r buy_cents:cents:r "
    "sell_cents:cents rate_bp:bp value_on:date counterparty_name:text",
    transitions=(
        ("quoted", "booked"),
        ("quoted", "cancelled"),
        ("booked", "settled"),
        ("booked", "cancelled"),
    ),
)
CURRENCY_POSITION = declare(
    "treasury_fx",
    "currency_position",
    "open,revalued,hedged,closed",
    "code:text:r currency:text:r position_cents:cents:r receivable_cents:cents "
    "payable_cents:cents as_of_on:date:r hedge_bp:bp",
    transitions=(
        ("open", "revalued"),
        ("open", "hedged"),
        ("open", "closed"),
        ("revalued", "hedged"),
        ("revalued", "closed"),
        ("hedged", "closed"),
    ),
)
FX_REVALUATION = declare(
    "treasury_fx",
    "fx_revaluation",
    "drafted,calculated,posted,reversed",
    "reference:text:r currency_position:ref:currency_position "
    "period_label:text:r gain_cents:cents:r rate_movement_bp:bp valued_on:date",
    transitions=(
        ("drafted", "calculated"),
        ("drafted", "reversed"),
        ("calculated", "posted"),
        ("calculated", "reversed"),
        ("posted", "reversed"),
    ),
)
BANK_ACCOUNT_RECORD = declare(
    "treasury_fx",
    "bank_account_record",
    "active,dormant,frozen,closed",
    "code:text:r bank_name:text:r currency:text:r balance_cents:cents:r "
    "opened_on:date signatories_count:count",
    transitions=(
        ("active", "dormant"),
        ("active", "frozen"),
        ("active", "closed"),
        ("dormant", "active"),
        ("dormant", "closed"),
        ("frozen", "active"),
        ("frozen", "closed"),
    ),
)
PAYMENT_RUN = declare(
    "treasury_fx",
    "payment_run",
    "drafted,approved,executed,failed,cancelled",
    "reference:text:r bank_account_record:ref:bank_account_record:r "
    "currency:text:r total_cents:cents:r payments_count:count:r scheduled_on:date",
    transitions=(
        ("drafted", "approved"),
        ("drafted", "cancelled"),
        ("approved", "executed"),
        ("approved", "failed"),
        ("approved", "cancelled"),
        ("failed", "drafted"),
    ),
)
FX_RATE_TABLE = declare(
    "treasury_fx",
    "fx_rate_table",
    "draft,published,superseded,withdrawn",
    "code:text:r base_currency:text:r quote_currency:text:r rate_bp:bp:r "
    "effective_on:date:r source_name:text pairs_count:count",
    transitions=(
        ("draft", "published"),
        ("draft", "withdrawn"),
        ("published", "superseded"),
        ("published", "withdrawn"),
    ),
)
HEDGING_CONTRACT = declare(
    "treasury_fx",
    "hedging_contract",
    "proposed,active,matured,terminated",
    "reference:text:r fx_deal:ref:fx_deal currency_position:ref:currency_position "
    "hedge_kind:enum:forward|option|collar|swap:r notional_cents:cents:r "
    "premium_cents:cents cover_bp:bp matures_on:date",
    transitions=(
        ("proposed", "active"),
        ("proposed", "terminated"),
        ("active", "matured"),
        ("active", "terminated"),
    ),
)
# NOTE: "cash_forecast" already exists in catalog_finance_ops, so the
# forecast entity here is named treasury_cash_forecast to avoid a collision.
TREASURY_CASH_FORECAST = declare(
    "treasury_fx",
    "treasury_cash_forecast",
    "draft,published,superseded,withdrawn",
    "reference:text:r period_label:text:r currency:text:r inflow_cents:cents:r "
    "outflow_cents:cents:r opening_balance_cents:cents forecast_on:date "
    "confidence_bp:bp",
    transitions=(
        ("draft", "published"),
        ("draft", "withdrawn"),
        ("published", "superseded"),
        ("published", "withdrawn"),
    ),
)

ENTITIES = (
    FX_DEAL,
    CURRENCY_POSITION,
    FX_REVALUATION,
    BANK_ACCOUNT_RECORD,
    PAYMENT_RUN,
    FX_RATE_TABLE,
    HEDGING_CONTRACT,
    TREASURY_CASH_FORECAST,
)
