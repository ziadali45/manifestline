"""Reports: electronics_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "electronics-pipeline",
            (
                ("shipments_by_state", "count", "electronics_shipment", "state"),
                ("lithium_declarations_by_state", "count", "lithium_cell_declaration", "state"),
                ("refurbishment_orders_by_state", "count", "device_refurbishment_order", "state"),
            ),
        ),
        (
            "electronics-freight-by-device-type",
            (
                (
                    "freight_cents_by_device_type",
                    "totals",
                    "electronics_shipment",
                    "device_type",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "electronics_shipment", "freight_cents"),
            ),
        ),
        (
            "electronics-refurbishment-costs",
            (
                (
                    "returned_refurbishment_totals",
                    "field_totals",
                    "device_refurbishment_order",
                    ("repair_cents", "unit_count"),
                    ("returned",),
                ),
                (
                    "insurance_premium_cents_by_state",
                    "totals",
                    "electronics_insurance_cover",
                    "state",
                    "premium_cents",
                    (),
                ),
            ),
        ),
    )
)
