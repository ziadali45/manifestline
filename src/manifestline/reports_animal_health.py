"""Reports: animal_health, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "animal-health-pipeline",
            (
                (
                    "applications_by_state",
                    "count",
                    "animal_health_certificate_application",
                    "state",
                ),
                ("inspections_by_state", "count", "veterinary_inspection", "state"),
                ("permits_by_state", "count", "livestock_movement_permit", "state"),
            ),
        ),
        (
            "animal-health-testing",
            (
                ("tests_by_disease", "count", "disease_test_result", "disease"),
                (
                    "lab_fees_cents_by_disease",
                    "totals",
                    "disease_test_result",
                    "disease",
                    "lab_fee_cents",
                    ("sampled",),
                ),
                (
                    "vaccination_totals",
                    "field_totals",
                    "vaccination_record",
                    ("animals_vaccinated", "cost_cents"),
                    ("administered", "certified"),
                ),
            ),
        ),
        (
            "animal-health-movement",
            (
                (
                    "permit_fees_cents_by_species",
                    "totals",
                    "livestock_movement_permit",
                    "species",
                    "permit_fee_cents",
                    ("expired", "revoked"),
                ),
                (
                    "passed_welfare_totals",
                    "field_totals",
                    "animal_welfare_check",
                    ("journey_hours", "rest_stops"),
                    ("passed",),
                ),
                ("quarantine_total", "money", "animal_quarantine_record", "total_cents"),
            ),
        ),
    )
)
