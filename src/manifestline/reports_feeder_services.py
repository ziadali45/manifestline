"""Reports: feeder_services, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "feeder-pipeline",
            (
                ("services_by_state", "count", "feeder_service", "state"),
                ("voyages_by_state", "count", "feeder_voyage", "state"),
                ("connections_by_state", "count", "transhipment_connection", "state"),
            ),
        ),
        (
            "feeder-slot-revenue",
            (
                (
                    "slot_cents_by_partner",
                    "totals",
                    "feeder_slot_allocation",
                    "partner",
                    "slot_rate_cents",
                    ("cancelled", "expired"),
                ),
                (
                    "connection_cents_by_hub",
                    "totals",
                    "transhipment_connection",
                    "hub_port",
                    "cost_cents",
                    ("cancelled", "missed"),
                ),
                ("slot_rate_total", "money", "feeder_slot_allocation", "slot_rate_cents"),
            ),
        ),
        (
            "feeder-performance",
            (
                (
                    "voyage_teu_totals",
                    "field_totals",
                    "feeder_voyage",
                    ("teu_loaded", "teu_discharged"),
                    ("completed",),
                ),
                (
                    "missed_connection_totals",
                    "field_totals",
                    "missed_connection_case",
                    ("extra_cost_cents", "affected_teu"),
                    ("compensated", "closed"),
                ),
            ),
        ),
    )
)
