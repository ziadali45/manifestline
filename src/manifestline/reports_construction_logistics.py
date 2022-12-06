"""Reports: construction_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "construction-logistics-pipeline",
            (
                ("plans_by_state", "count", "construction_logistics_plan", "state"),
                ("crane_deliveries_by_state", "count", "tower_crane_delivery", "state"),
                ("ready_mix_by_state", "count", "ready_mix_delivery", "state"),
            ),
        ),
        (
            "construction-budget-by-project-type",
            (
                (
                    "budget_cents_by_project_type",
                    "totals",
                    "construction_logistics_plan",
                    "project_type",
                    "budget_cents",
                    ("cancelled",),
                ),
                ("budget", "money", "construction_logistics_plan", "budget_cents"),
            ),
        ),
        (
            "construction-delivery-costs",
            (
                (
                    "erected_steel_totals",
                    "field_totals",
                    "structural_steel_delivery",
                    ("freight_cents", "tonnes"),
                    ("erected",),
                ),
                (
                    "crane_haulage_cents_by_state",
                    "totals",
                    "tower_crane_delivery",
                    "state",
                    "haulage_cents",
                    (),
                ),
            ),
        ),
    )
)
