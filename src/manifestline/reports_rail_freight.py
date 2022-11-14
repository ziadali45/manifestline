"""Reports: rail_freight, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "rail-pipeline",
            (
                ("consignments_by_state", "count", "rail_consignment", "state"),
                ("delays_by_cause", "count", "rail_delay", "cause"),
                ("slots_by_state", "count", "train_slot", "state"),
            ),
        ),
        (
            "rail-freight-by-origin",
            (
                (
                    "freight_cents_by_origin",
                    "totals",
                    "rail_consignment",
                    "origin_station",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "rail_consignment",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "rail-delay-costs",
            (
                (
                    "compensation_cents_by_cause",
                    "totals",
                    "rail_delay",
                    "cause",
                    "compensation_cents",
                    (),
                ),
                (
                    "delay_totals",
                    "field_totals",
                    "rail_delay",
                    ("delay_minutes", "compensation_cents"),
                    (),
                ),
            ),
        ),
    )
)
rail_pipeline = REGISTRY["rail-pipeline"]
rail_freight_by_origin = REGISTRY["rail-freight-by-origin"]
rail_delay_costs = REGISTRY["rail-delay-costs"]
