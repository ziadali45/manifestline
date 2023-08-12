"""Reports: crew_change, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "crew-change-pipeline",
            (
                ("requests_by_state", "count", "crew_change_request", "state"),
                ("travel_orders_by_mode", "count", "crew_travel_order", "mode"),
                (
                    "visa_applications_by_state",
                    "count",
                    "crew_visa_application",
                    "state",
                ),
            ),
        ),
        (
            "crew-change-agency-by-port",
            (
                (
                    "agency_cents_by_port",
                    "totals",
                    "crew_change_request",
                    "port_name",
                    "agency_cents",
                    ("cancelled",),
                ),
                (
                    "agency_total_cents",
                    "money",
                    "crew_change_request",
                    "agency_cents",
                    "agency_known",
                ),
            ),
        ),
        (
            "crew-change-travel-costs",
            (
                (
                    "travelled_order_totals",
                    "field_totals",
                    "crew_travel_order",
                    ("fare_cents", "passenger_count"),
                    ("travelled",),
                ),
                (
                    "visa_cents_by_state",
                    "totals",
                    "crew_visa_application",
                    "state",
                    "visa_cents",
                    (),
                ),
            ),
        ),
    )
)
crew_change_pipeline = REGISTRY["crew-change-pipeline"]
crew_change_agency_by_port = REGISTRY["crew-change-agency-by-port"]
crew_change_travel_costs = REGISTRY["crew-change-travel-costs"]
