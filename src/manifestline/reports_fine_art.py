"""Reports: fine_art, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "fine-art-pipeline",
            (
                ("shipments_by_state", "count", "fine_art_shipment", "state"),
                ("pieces_by_state", "count", "fine_art_piece", "state"),
                ("condition_checks_by_state", "count", "fine_art_condition_check", "state"),
            ),
        ),
        (
            "fine-art-value-by-medium",
            (
                (
                    "insured_value_cents_by_medium",
                    "totals",
                    "fine_art_piece",
                    "medium",
                    "insured_value_cents",
                    ("returned",),
                ),
                ("insured_value", "money", "fine_art_piece", "insured_value_cents"),
            ),
        ),
        (
            "fine-art-crate-and-loan",
            (
                (
                    "sealed_crate_totals",
                    "field_totals",
                    "fine_art_crate",
                    ("build_cost_cents", "internal_width_mm"),
                    ("sealed",),
                ),
                (
                    "loan_fee_cents_by_state",
                    "totals",
                    "fine_art_loan_agreement",
                    "state",
                    "loan_fee_cents",
                    (),
                ),
            ),
        ),
    )
)
