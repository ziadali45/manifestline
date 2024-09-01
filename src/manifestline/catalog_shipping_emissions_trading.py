"""Catalogue declarations: shipping_emissions_trading."""

from manifestline.declarations import declare

EMISSIONS_VOYAGE_ACCOUNT = declare(
    "emissions_voyage_account",
    "opened,monitored,verified,surrendered,cancelled",
    "reference:text:r scheme:enum:eu_ets|fuel_eu|imo_net_zero|uk_ets:r vessel_name:text:r "
    "voyage_count:count freight_cents:cents opened_on:date",
    transitions="opened>monitored opened>cancelled monitored>verified verified>surrendered",
)
EMISSIONS_ALLOWANCE_PURCHASE = declare(
    "emissions_allowance_purchase",
    "ordered,executed,delivered,settled,cancelled",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r "
    "allowance_kind:enum:spot|future|auction:r allowance_count:count purchase_cents:cents "
    "executed_on:date",
    transitions="ordered>executed ordered>cancelled executed>delivered delivered>settled",
)
EMISSIONS_MONITORING_REPORT = declare(
    "emissions_monitoring_report",
    "drafted,submitted,passed,failed,corrected",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r fuel_grams:grams "
    "co2_grams:grams report_cents:cents submitted_on:date",
    transitions="drafted>submitted submitted>passed submitted>failed failed>corrected "
    "corrected>submitted",
)
EMISSIONS_FUEL_INTENSITY_POOL = declare(
    "emissions_fuel_intensity_pool",
    "formed,balanced,verified,dissolved",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r pool_name:text:r "
    "vessel_count:count surplus_bp:bp pooling_cents:cents formed_on:date",
    transitions="formed>balanced balanced>verified verified>dissolved",
)
EMISSIONS_SURCHARGE_INVOICE = declare(
    "emissions_surcharge_invoice",
    "drafted,issued,paid,overdue,credited",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r "
    "customer_name:text:r surcharge_bp:bp invoice_cents:cents issued_on:date",
    transitions="drafted>issued issued>paid issued>overdue overdue>paid issued>credited",
)
EMISSIONS_VERIFIER_ENGAGEMENT = declare(
    "emissions_verifier_engagement",
    "tendered,engaged,audited,closed,rejected",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r "
    "verifier_name:text:r audit_day_count:count engagement_cents:cents engaged_on:date",
    transitions="tendered>engaged tendered>rejected engaged>audited audited>closed",
)
EMISSIONS_ALLOWANCE_SURRENDER = declare(
    "emissions_allowance_surrender",
    "calculated,submitted,accepted,rejected",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r "
    "allowance_count:count shortfall_count:count surrender_cents:cents submitted_on:date",
    transitions="calculated>submitted submitted>accepted submitted>rejected",
)
EMISSIONS_BIOFUEL_CLAIM = declare(
    "emissions_biofuel_claim",
    "claimed,evidenced,passed,failed,credited",
    "emissions_voyage_account:ref:emissions_voyage_account:r code:text:r "
    "fuel_kind:enum:hvo|fame|bio_methanol|bio_lng:r saving_bp:bp claim_cents:cents "
    "claimed_on:date",
    transitions="claimed>evidenced evidenced>passed evidenced>failed passed>credited",
)
ENTITIES = (
    EMISSIONS_VOYAGE_ACCOUNT,
    EMISSIONS_ALLOWANCE_PURCHASE,
    EMISSIONS_MONITORING_REPORT,
    EMISSIONS_FUEL_INTENSITY_POOL,
    EMISSIONS_SURCHARGE_INVOICE,
    EMISSIONS_VERIFIER_ENGAGEMENT,
    EMISSIONS_ALLOWANCE_SURRENDER,
    EMISSIONS_BIOFUEL_CLAIM,
)
