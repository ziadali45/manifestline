"""Reports: cosmetics_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cosmetics-logistics-pipeline": (
            "consignments_by_state=count:cosmetics_consignment.state",
            "cosmetics_sample_kit_by_campaign_name=count:cosmetics_sample_kit.campaign_name",
            "cosmetics_expiry_check_by_state=count:cosmetics_expiry_check.state",
        ),
        "cosmetics-logistics-by-product-family": (
            "freight_cents_by_product_family=totals:"
            "cosmetics_consignment.product_family:freight_cents:!cancelled",
            "freight_total_cents=money:cosmetics_consignment.freight_cents:freight_known",
        ),
        "cosmetics-logistics-sample-kit-costs": (
            "shipped_cosmetics_sample_kit_totals=field_totals:"
            "cosmetics_sample_kit(kit_cents,kit_count):shipped",
            "check_cents_by_state=totals:cosmetics_expiry_check.state:check_cents",
        ),
    }
)
cosmetics_logistics_pipeline = REGISTRY["cosmetics-logistics-pipeline"]
cosmetics_logistics_by_product_family = REGISTRY["cosmetics-logistics-by-product-family"]
cosmetics_logistics_sample_kit_costs = REGISTRY["cosmetics-logistics-sample-kit-costs"]
