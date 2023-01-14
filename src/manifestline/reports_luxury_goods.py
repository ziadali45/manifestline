"""Reports: luxury_goods, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "luxury-goods-pipeline",
            (
                ("consignments_by_state", "count", "luxury_consignment", "state"),
                ("valuations_by_state", "count", "luxury_insurance_valuation", "state"),
                ("returns_by_state", "count", "luxury_return_authorisation", "state"),
            ),
        ),
        (
            "luxury-freight-by-category",
            (
                (
                    "freight_cents_by_category",
                    "totals",
                    "luxury_consignment",
                    "category",
                    "freight_cents",
                    ("returned",),
                ),
                ("freight", "money", "luxury_consignment", "freight_cents"),
            ),
        ),
        (
            "luxury-valuation-and-returns",
            (
                (
                    "valued_totals",
                    "field_totals",
                    "luxury_insurance_valuation",
                    ("appraised_value_cents", "premium_cents"),
                    ("valued",),
                ),
                (
                    "refund_cents_by_state",
                    "totals",
                    "luxury_return_authorisation",
                    "state",
                    "refund_cents",
                    (),
                ),
            ),
        ),
    )
)
