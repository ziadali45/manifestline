"""Reports: exhibition_freight, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "exhibition-freight-pipeline",
            (
                ("shipments_by_state", "count", "exhibition_shipment", "state"),
                ("crates_by_state", "count", "exhibit_crate_record", "state"),
                (
                    "condition_reports_by_condition",
                    "count",
                    "exhibit_condition_report",
                    "condition",
                ),
            ),
        ),
        (
            "exhibition-freight-by-fair",
            (
                (
                    "freight_cents_by_fair",
                    "totals",
                    "exhibition_shipment",
                    "fair_name",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("shipments_by_fair", "count", "exhibition_shipment", "fair_name"),
                ("freight_total", "money", "exhibition_shipment", "freight_cents"),
            ),
        ),
        (
            "exhibition-cover-costs",
            (
                (
                    "bound_cover_totals",
                    "field_totals",
                    "exhibition_insurance_cover",
                    ("insured_value_cents", "premium_cents"),
                    ("bound",),
                ),
                (
                    "customs_duty_cents_by_state",
                    "totals",
                    "exhibition_customs_entry",
                    "state",
                    "duty_cents",
                    ("closed",),
                ),
            ),
        ),
    )
)
