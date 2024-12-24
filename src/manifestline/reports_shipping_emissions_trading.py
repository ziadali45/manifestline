"""Reports: shipping_emissions_trading, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "shipping-emissions-trading-pipeline": (
            "accounts_by_state=count:emissions_voyage_account.state",
            (
                "emissions_allowance_purchase_by_allowance_kind="
                "count:emissions_allowance_purchase.allowance_kind"
            ),
            "emissions_monitoring_report_by_state=count:emissions_monitoring_report.state",
        ),
        "shipping-emissions-trading-by-scheme": (
            (
                "freight_cents_by_scheme="
                "totals:emissions_voyage_account.scheme:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:emissions_voyage_account.freight_cents:freight_known",
        ),
        "shipping-emissions-trading-allowance-purchase-costs": (
            (
                "settled_emissions_allowance_purchase_totals="
                "field_totals:emissions_allowance_purchase(purchase_cents,allowance_count):settled"
            ),
            "report_cents_by_state=totals:emissions_monitoring_report.state:report_cents",
        ),
    }
)
shipping_emissions_trading_pipeline = REGISTRY["shipping-emissions-trading-pipeline"]
shipping_emissions_trading_by_scheme = REGISTRY["shipping-emissions-trading-by-scheme"]
shipping_emissions_trading_allowance_purchase_costs = REGISTRY[
    "shipping-emissions-trading-allowance-purchase-costs"
]
