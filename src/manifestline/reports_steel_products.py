"""Reports: steel_products, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "steel-pipeline",
            (
                ("shipments_by_state", "count", "steel_shipment", "state"),
                ("coils_by_state", "count", "steel_coil", "state"),
                ("claims_by_state", "count", "rust_damage_claim", "state"),
            ),
        ),
        (
            "steel-freight-by-product-form",
            (
                (
                    "freight_cents_by_product_form",
                    "totals",
                    "steel_shipment",
                    "product_form",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "steel_shipment", "freight_cents"),
            ),
        ),
        (
            "steel-claim-costs",
            (
                (
                    "settled_claim_totals",
                    "field_totals",
                    "rust_damage_claim",
                    ("claim_cents", "affected_coils"),
                    ("settled",),
                ),
                (
                    "storage_cents_by_warehouse",
                    "totals",
                    "steel_storage_lot",
                    "warehouse_name",
                    "storage_cents",
                    (),
                ),
            ),
        ),
    )
)
