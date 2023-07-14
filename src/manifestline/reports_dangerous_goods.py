"""Reports: dangerous_goods, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "dangerous-goods-pipeline",
            (
                ("consignments_by_state", "count", "hazmat_consignment", "state"),
                (
                    "package_checks_by_type",
                    "count",
                    "hazmat_package_check",
                    "package_type",
                ),
                (
                    "classification_reviews_by_state",
                    "count",
                    "dg_classification_review",
                    "state",
                ),
            ),
        ),
        (
            "dangerous-goods-freight-by-hazard-class",
            (
                (
                    "freight_cents_by_hazard_class",
                    "totals",
                    "hazmat_consignment",
                    "hazard_class",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "hazmat_consignment",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "dangerous-goods-incident-costs",
            (
                (
                    "passed_package_check_totals",
                    "field_totals",
                    "hazmat_package_check",
                    ("check_fee_cents", "defect_count"),
                    ("passed",),
                ),
                (
                    "review_fee_cents_by_state",
                    "totals",
                    "dg_classification_review",
                    "state",
                    "review_fee_cents",
                    (),
                ),
            ),
        ),
    )
)
dangerous_goods_pipeline = REGISTRY["dangerous-goods-pipeline"]
dangerous_goods_freight_by_hazard_class = REGISTRY["dangerous-goods-freight-by-hazard-class"]
dangerous_goods_incident_costs = REGISTRY["dangerous-goods-incident-costs"]
