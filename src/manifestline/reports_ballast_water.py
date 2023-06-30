"""Reports: ballast_water, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "ballast-water-pipeline",
            (
                ("plans_by_state", "count", "ballast_water_plan", "state"),
                (
                    "treatment_runs_by_system",
                    "count",
                    "ballast_treatment_run",
                    "system_type",
                ),
                ("samples_by_state", "count", "ballast_sampling_record", "state"),
            ),
        ),
        (
            "ballast-water-plan-cost-by-method",
            (
                (
                    "plan_cents_by_method",
                    "totals",
                    "ballast_water_plan",
                    "method",
                    "plan_cents",
                    ("cancelled",),
                ),
                (
                    "plan_total_cents",
                    "money",
                    "ballast_water_plan",
                    "plan_cents",
                    "plan_known",
                ),
            ),
        ),
        (
            "ballast-water-treatment-costs",
            (
                (
                    "completed_treatment_totals",
                    "field_totals",
                    "ballast_treatment_run",
                    ("treatment_cents", "energy_kwh"),
                    ("completed",),
                ),
                (
                    "sample_fee_cents_by_state",
                    "totals",
                    "ballast_sampling_record",
                    "state",
                    "sample_fee_cents",
                    (),
                ),
            ),
        ),
    )
)
ballast_water_pipeline = REGISTRY["ballast-water-pipeline"]
ballast_water_plan_cost_by_method = REGISTRY["ballast-water-plan-cost-by-method"]
ballast_water_treatment_costs = REGISTRY["ballast-water-treatment-costs"]
