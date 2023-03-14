"""Reports: textile_garments, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "textile-garment-pipeline",
            (
                ("shipments_by_state", "count", "garment_shipment", "state"),
                ("inspections_by_state", "count", "garment_inspection", "state"),
                ("rework_orders_by_state", "count", "garment_rework_order", "state"),
            ),
        ),
        (
            "textile-freight-by-garment-type",
            (
                (
                    "freight_cents_by_garment_type",
                    "totals",
                    "garment_shipment",
                    "garment_type",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "garment_shipment", "freight_cents"),
            ),
        ),
        (
            "textile-rework-costs",
            (
                (
                    "completed_rework_totals",
                    "field_totals",
                    "garment_rework_order",
                    ("rework_cents", "piece_count"),
                    ("completed",),
                ),
                (
                    "inspection_fee_cents_by_state",
                    "totals",
                    "garment_inspection",
                    "state",
                    "fee_cents",
                    (),
                ),
            ),
        ),
    )
)
