"""Reports: chemical_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "chemical-logistics-pipeline",
            (
                ("shipments_by_state", "count", "chemical_shipment", "state"),
                ("spill_responses_by_state", "count", "chemical_spill_response", "state"),
                ("sds_reviews_by_state", "count", "safety_data_sheet_review", "state"),
            ),
        ),
        (
            "chemical-freight-by-hazard-division",
            (
                (
                    "freight_cents_by_hazard_division",
                    "totals",
                    "chemical_shipment",
                    "hazard_division",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "chemical_shipment", "freight_cents"),
            ),
        ),
        (
            "chemical-spill-costs",
            (
                (
                    "closed_spill_totals",
                    "field_totals",
                    "chemical_spill_response",
                    ("cleanup_cents", "spilled_grams"),
                    ("closed",),
                ),
                (
                    "ibc_reconditioning_cost_cents_by_state",
                    "totals",
                    "ibc_reconditioning_order",
                    "state",
                    "cost_cents",
                    (),
                ),
            ),
        ),
    )
)
