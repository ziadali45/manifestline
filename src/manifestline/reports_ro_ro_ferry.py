"""Reports: ro_ro_ferry, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "ro-ro-ferry-pipeline",
            (
                ("sailings_by_state", "count", "ferry_sailing", "state"),
                ("vehicle_bookings_by_type", "count", "vehicle_deck_booking", "vehicle_type"),
                ("delay_notices_by_cause", "count", "ferry_delay_notice", "cause"),
            ),
        ),
        (
            "ro-ro-ferry-fares-by-route",
            (
                (
                    "freight_cents_by_route",
                    "totals",
                    "ferry_sailing",
                    "route_name",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "ferry_sailing",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "ro-ro-ferry-deck-costs",
            (
                (
                    "completed_ramp_totals",
                    "field_totals",
                    "ramp_operation",
                    ("service_cents", "vehicles_loaded"),
                    ("completed",),
                ),
                (
                    "delay_compensation_cents_by_state",
                    "totals",
                    "ferry_delay_notice",
                    "state",
                    "compensation_cents",
                    (),
                ),
            ),
        ),
    )
)
ro_ro_ferry_pipeline = REGISTRY["ro-ro-ferry-pipeline"]
ro_ro_ferry_fares_by_route = REGISTRY["ro-ro-ferry-fares-by-route"]
ro_ro_ferry_deck_costs = REGISTRY["ro-ro-ferry-deck-costs"]
