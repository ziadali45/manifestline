"""Reports: container_leasing, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "lease-pipeline",
            (
                ("agreements_by_state", "count", "lease_agreement", "state"),
                ("units_by_type", "count", "container_lease_unit", "equipment_type"),
                ("units_by_state", "count", "container_lease_unit", "state"),
            ),
        ),
        (
            "lease-revenue",
            (
                (
                    "monthly_cents_by_lessee",
                    "totals",
                    "lease_agreement",
                    "lessee_name",
                    "monthly_rate_cents",
                    ("terminated", "expired"),
                ),
                (
                    "invoiced_total_cents",
                    "money",
                    "lease_invoice_run",
                    "total_cents",
                    "invoiced_known",
                ),
            ),
        ),
        (
            "lease-damage-costs",
            (
                (
                    "survey_fee_cents_by_severity",
                    "totals",
                    "damage_survey",
                    "severity",
                    "survey_fee_cents",
                    (),
                ),
                (
                    "repair_totals",
                    "field_totals",
                    "repair_estimate",
                    ("labour_cents", "parts_cents", "total_cents"),
                    (),
                ),
            ),
        ),
    )
)
lease_pipeline = REGISTRY["lease-pipeline"]
lease_revenue = REGISTRY["lease-revenue"]
lease_damage_costs = REGISTRY["lease-damage-costs"]
