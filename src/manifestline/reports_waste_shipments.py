"""Reports: waste_shipments, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "waste-shipments-pipeline",
            (
                ("shipments_by_state", "count", "waste_shipment", "state"),
                ("transfer_notes_by_state", "count", "waste_transfer_note", "state"),
                ("facility_receipts_by_state", "count", "recycling_facility_receipt", "state"),
            ),
        ),
        (
            "waste-freight-by-category",
            (
                (
                    "freight_cents_by_waste_category",
                    "totals",
                    "waste_shipment",
                    "waste_category",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "waste_shipment", "freight_cents"),
            ),
        ),
        (
            "waste-disposal-costs",
            (
                (
                    "closed_receipt_totals",
                    "field_totals",
                    "recycling_facility_receipt",
                    ("gate_fee_cents", "accepted_grams"),
                    ("closed",),
                ),
                (
                    "scrap_metal_sale_cents_by_state",
                    "totals",
                    "scrap_metal_lot",
                    "state",
                    "sale_cents",
                    (),
                ),
            ),
        ),
    )
)
