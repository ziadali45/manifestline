"""Reports: inland_waterway, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "inland-waterway-pipeline",
            (
                ("voyages_by_state", "count", "barge_voyage", "state"),
                ("lock_transits_by_state", "count", "lock_transit", "state"),
                ("port_calls_by_state", "count", "inland_port_call", "state"),
            ),
        ),
        (
            "inland-waterway-freight-by-waterway",
            (
                (
                    "freight_cents_by_waterway",
                    "totals",
                    "barge_voyage",
                    "waterway",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "barge_voyage",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "inland-waterway-transit-costs",
            (
                (
                    "cleared_lock_totals",
                    "field_totals",
                    "lock_transit",
                    ("lock_fee_cents", "waiting_minutes"),
                    ("cleared",),
                ),
                (
                    "toll_cents_by_state",
                    "totals",
                    "canal_toll_assessment",
                    "state",
                    "toll_cents",
                    (),
                ),
            ),
        ),
    )
)
inland_waterway_pipeline = REGISTRY["inland-waterway-pipeline"]
inland_waterway_freight_by_waterway = REGISTRY["inland-waterway-freight-by-waterway"]
inland_waterway_transit_costs = REGISTRY["inland-waterway-transit-costs"]
