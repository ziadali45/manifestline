"""Reports: empty_repositioning, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "empty-repositioning-pipeline",
            (
                ("plans_by_state", "count", "empty_repositioning_plan", "state"),
                ("moves_by_state", "count", "empty_container_move", "state"),
                ("forecasts_by_state", "count", "container_deficit_forecast", "state"),
            ),
        ),
        (
            "empty-repositioning-cost-by-origin",
            (
                (
                    "reposition_cents_by_origin",
                    "totals",
                    "empty_repositioning_plan",
                    "origin_depot",
                    "reposition_cents",
                    ("cancelled",),
                ),
                (
                    "reposition_total_cents",
                    "money",
                    "empty_repositioning_plan",
                    "reposition_cents",
                    "reposition_known",
                ),
            ),
        ),
        (
            "empty-repositioning-moves",
            (
                (
                    "arrived_move_totals",
                    "field_totals",
                    "empty_container_move",
                    ("haulage_cents", "transit_days"),
                    ("arrived",),
                ),
                (
                    "surplus_storage_cents_by_state",
                    "totals",
                    "depot_surplus_snapshot",
                    "state",
                    "storage_cents",
                    (),
                ),
            ),
        ),
    )
)
empty_repositioning_pipeline = REGISTRY["empty-repositioning-pipeline"]
empty_repositioning_cost_by_origin = REGISTRY["empty-repositioning-cost-by-origin"]
empty_repositioning_moves = REGISTRY["empty-repositioning-moves"]
