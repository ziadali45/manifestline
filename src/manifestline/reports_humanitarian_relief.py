"""Reports: humanitarian_relief, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "humanitarian-relief-pipeline",
            (
                ("shipments_by_state", "count", "relief_shipment", "state"),
                ("lots_by_state", "count", "relief_supply_lot", "state"),
                ("assessments_by_priority", "count", "relief_needs_assessment", "priority"),
            ),
        ),
        (
            "humanitarian-relief-freight-by-programme",
            (
                (
                    "freight_cents_by_programme",
                    "totals",
                    "relief_shipment",
                    "aid_programme",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("shipments_by_programme", "count", "relief_shipment", "aid_programme"),
                ("freight_total", "money", "relief_shipment", "freight_cents"),
            ),
        ),
        (
            "humanitarian-relief-distribution-costs",
            (
                (
                    "completed_distribution_totals",
                    "field_totals",
                    "relief_distribution_record",
                    ("distribution_cents", "beneficiary_count"),
                    ("completed",),
                ),
                (
                    "lot_value_cents_by_state",
                    "totals",
                    "relief_supply_lot",
                    "state",
                    "value_cents",
                    ("distributed",),
                ),
            ),
        ),
    )
)
