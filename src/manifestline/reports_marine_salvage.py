"""Reports: marine_salvage, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "salvage-pipeline",
            (
                ("cases_by_state", "count", "salvage_case", "state"),
                ("tugs_by_state", "count", "salvage_tug_deployment", "state"),
                ("containments_by_state", "count", "pollution_containment", "state"),
            ),
        ),
        (
            "salvage-value-by-casualty",
            (
                (
                    "salved_cents_by_casualty",
                    "totals",
                    "salvage_case",
                    "casualty_kind",
                    "salved_value_cents",
                    ("cancelled",),
                ),
                (
                    "salved_total_cents",
                    "money",
                    "salvage_case",
                    "salved_value_cents",
                    "salved_known",
                ),
            ),
        ),
        (
            "salvage-costs",
            (
                (
                    "on_station_tug_totals",
                    "field_totals",
                    "salvage_tug_deployment",
                    ("day_rate_cents", "bollard_pull_tonnes"),
                    ("on_station",),
                ),
                (
                    "security_cents_by_state",
                    "totals",
                    "salvage_security",
                    "state",
                    "amount_cents",
                    (),
                ),
            ),
        ),
    )
)
salvage_pipeline = REGISTRY["salvage-pipeline"]
salvage_value_by_casualty = REGISTRY["salvage-value-by-casualty"]
salvage_costs = REGISTRY["salvage-costs"]
