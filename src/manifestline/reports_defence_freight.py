"""Reports: defence_freight, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "defence-freight-pipeline",
            (
                ("consignments_by_state", "count", "defence_consignment", "state"),
                (
                    "escort_plans_by_level",
                    "count",
                    "defence_escort_plan",
                    "escort_level",
                ),
                (
                    "movement_orders_by_state",
                    "count",
                    "defence_movement_order",
                    "state",
                ),
            ),
        ),
        (
            "defence-freight-by-category",
            (
                (
                    "freight_cents_by_category",
                    "totals",
                    "defence_consignment",
                    "cargo_category",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "defence_consignment",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "defence-freight-escort-costs",
            (
                (
                    "deployed_escort_totals",
                    "field_totals",
                    "defence_escort_plan",
                    ("escort_cents", "personnel_count"),
                    ("deployed",),
                ),
                (
                    "movement_cents_by_state",
                    "totals",
                    "defence_movement_order",
                    "state",
                    "movement_cents",
                    (),
                ),
            ),
        ),
    )
)
defence_freight_pipeline = REGISTRY["defence-freight-pipeline"]
defence_freight_by_category = REGISTRY["defence-freight-by-category"]
defence_freight_escort_costs = REGISTRY["defence-freight-escort-costs"]
