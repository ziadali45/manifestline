"""Reports: sports_event, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sports-event-pipeline": (
            "consignments_by_state=count:sports_event_consignment.state",
            "timing_systems_by_type=count:sports_timing_system.system_type",
            "athlete_transports_by_state=count:sports_athlete_transport.state",
        ),
        "sports-event-by-discipline": (
            "freight_by_discipline=totals:sports_event_consignment.discipline:freight_cents:!cancelled",
            "freight_total_cents=money:sports_event_consignment.freight_cents:freight_known",
        ),
        "sports-event-timing-costs": (
            "live_timing_totals=field_totals:sports_timing_system(timing_cents,sensor_count):live",
            "transport_cents_by_state=totals:sports_athlete_transport.state:transport_cents",
        ),
    }
)
sports_event_pipeline = REGISTRY["sports-event-pipeline"]
sports_event_by_discipline = REGISTRY["sports-event-by-discipline"]
sports_event_timing_costs = REGISTRY["sports-event-timing-costs"]
