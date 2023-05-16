"""Reports: towage, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "towage-pipeline",
            (
                ("jobs_by_state", "count", "towage_job", "state"),
                ("dispatches_by_state", "count", "tug_dispatch", "state"),
                ("delays_by_cause", "count", "towage_delay", "cause"),
            ),
        ),
        (
            "towage-revenue-by-kind",
            (
                (
                    "towage_cents_by_kind",
                    "totals",
                    "towage_job",
                    "tow_kind",
                    "towage_cents",
                    ("cancelled",),
                ),
                (
                    "towage_total_cents",
                    "money",
                    "towage_job",
                    "towage_cents",
                    "towage_known",
                ),
            ),
        ),
        (
            "towage-charges",
            (
                (
                    "completed_assist_totals",
                    "field_totals",
                    "berthing_assist",
                    ("charge_cents", "assist_minutes"),
                    ("completed",),
                ),
                (
                    "delay_cents_by_state",
                    "totals",
                    "towage_delay",
                    "state",
                    "demurrage_cents",
                    (),
                ),
            ),
        ),
    )
)
towage_pipeline = REGISTRY["towage-pipeline"]
towage_revenue_by_kind = REGISTRY["towage-revenue-by-kind"]
towage_charges = REGISTRY["towage-charges"]
