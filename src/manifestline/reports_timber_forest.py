"""Reports: timber_forest, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "timber-forest-pipeline",
            (
                ("shipments_by_state", "count", "timber_shipment", "state"),
                ("permits_by_state", "count", "harvest_permit", "state"),
                ("grading_by_grade", "count", "timber_grading_report", "grade"),
            ),
        ),
        (
            "timber-freight-by-species",
            (
                (
                    "freight_cents_by_species",
                    "totals",
                    "timber_shipment",
                    "species",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("shipments_by_species", "count", "timber_shipment", "species"),
                ("freight_total", "money", "timber_shipment", "freight_cents"),
            ),
        ),
        (
            "timber-compliance-costs",
            (
                (
                    "approved_permit_totals",
                    "field_totals",
                    "harvest_permit",
                    ("fee_cents", "concession_area_hectares"),
                    ("approved",),
                ),
                (
                    "grading_fee_cents_by_state",
                    "totals",
                    "timber_grading_report",
                    "state",
                    "fee_cents",
                    ("disputed",),
                ),
            ),
        ),
    )
)
