"""Catalogue declarations: pricing."""

from manifestline.declarations import declare

PRICING_CONTRACT = declare(
    "pricing",
    "pricing_contract",
    "draft,active,expired,terminated",
    "reference:text:r client_account:ref:client_account:r starts_on:date ends_on:date",
)
SURCHARGE = declare(
    "pricing",
    "surcharge",
    "draft,active,expired",
    "code:text:r label:text:r amount_cents:cents:r valid_from:date valid_until:date",
)
TARIFF_TABLE = declare(
    "pricing",
    "tariff_table",
    "draft,published,superseded",
    "code:text:r origin:text:r destination:text:r published_on:date",
)
DISCOUNT_AGREEMENT = declare(
    "pricing",
    "discount_agreement",
    "draft,active,expired",
    "client_account:ref:client_account:r discount_bp:bp:r starts_on:date ends_on:date",
)
REBATE = declare(
    "pricing",
    "rebate",
    "accrued,approved,paid,forfeited",
    "client_account:ref:client_account:r amount_cents:cents:r period_label:text",
)
MINIMUM_CHARGE = declare(
    "pricing",
    "minimum_charge",
    "active,retired",
    "kind:enum:freight|handling|customs|haulage|documentation|insurance|other:r "
    "amount_cents:cents:r",
)
CURRENCY_ADJUSTMENT = declare(
    "pricing",
    "currency_adjustment",
    "draft,active,expired",
    "currency:text:r adjustment_bp:bp:r effective_on:date",
)
RATE_REVIEW = declare(
    "pricing",
    "rate_review",
    "scheduled,held,actions_open,closed",
    "period_label:text:r held_on:date chair:text",
)

ENTITIES = (
    PRICING_CONTRACT,
    SURCHARGE,
    TARIFF_TABLE,
    DISCOUNT_AGREEMENT,
    REBATE,
    MINIMUM_CHARGE,
    CURRENCY_ADJUSTMENT,
    RATE_REVIEW,
)
