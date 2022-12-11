"""Reports: plant_health, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "plant-health-pipeline",
            (
                (
                    "applications_by_state",
                    "count",
                    "plant_health_certificate_application",
                    "state",
                ),
                ("inspections_by_state", "count", "phytosanitary_inspection", "state"),
                ("sites_by_state", "count", "growing_site_registration", "state"),
            ),
        ),
        (
            "plant-health-inspection-outcomes",
            (
                (
                    "treatment_cost_cents_by_kind",
                    "totals",
                    "plant_treatment_record",
                    "treatment_kind",
                    "cost_cents",
                    ("failed",),
                ),
                (
                    "passed_inspection_totals",
                    "field_totals",
                    "phytosanitary_inspection",
                    ("fee_cents", "sample_count"),
                    ("passed",),
                ),
                (
                    "interception_totals",
                    "field_totals",
                    "pest_interception_record",
                    ("specimens", "treatment_cents"),
                    ("treated", "released"),
                ),
            ),
        ),
        (
            "plant-health-registration",
            (
                (
                    "passport_fees_cents_by_species",
                    "totals",
                    "plant_passport_issuance",
                    "species",
                    "fee_cents",
                    ("voided",),
                ),
                (
                    "active_mark_totals",
                    "field_totals",
                    "wood_packaging_mark",
                    ("pallets_count", "licence_fee_cents"),
                    ("active",),
                ),
                ("penalty", "money", "plant_health_noncompliance", "penalty_cents"),
            ),
        ),
    )
)
