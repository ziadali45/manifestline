"""Reports: short_sea, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "short-sea-pipeline",
            (
                ("sailings_by_state", "count", "short_sea_sailing", "state"),
                ("slots_by_state", "count", "short_sea_slot", "state"),
                ("manifests_by_type", "count", "short_sea_manifest", "manifest_type"),
            ),
        ),
        (
            "short-sea-freight-by-route",
            (
                (
                    "freight_cents_by_route",
                    "totals",
                    "short_sea_sailing",
                    "route_name",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "short_sea_sailing",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "short-sea-call-costs",
            (
                (
                    "departed_call_totals",
                    "field_totals",
                    "port_rotation_call",
                    ("call_cost_cents", "dwell_hours"),
                    ("departed",),
                ),
                (
                    "connection_penalty_cents_by_state",
                    "totals",
                    "short_sea_connection",
                    "state",
                    "penalty_cents",
                    (),
                ),
            ),
        ),
    )
)
short_sea_pipeline = REGISTRY["short-sea-pipeline"]
short_sea_freight_by_route = REGISTRY["short-sea-freight-by-route"]
short_sea_call_costs = REGISTRY["short-sea-call-costs"]
