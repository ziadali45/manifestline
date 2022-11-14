"""Reports: reefer, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "reefer-pipeline",
            (
                ("bookings_by_state", "count", "reefer_booking", "state"),
                ("alarms_by_severity", "count", "reefer_alarm", "severity"),
                ("breaches_by_state", "count", "cold_chain_breach", "state"),
            ),
        ),
        (
            "reefer-freight-by-commodity",
            (
                (
                    "freight_cents_by_commodity",
                    "totals",
                    "reefer_booking",
                    "commodity",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "reefer_booking",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "reefer-incident-costs",
            (
                (
                    "cleared_alarm_totals",
                    "field_totals",
                    "reefer_alarm",
                    ("repair_cents", "response_minutes"),
                    ("cleared",),
                ),
                (
                    "breach_value_cents_by_state",
                    "totals",
                    "cold_chain_breach",
                    "state",
                    "cargo_value_cents",
                    (),
                ),
            ),
        ),
    )
)
reefer_pipeline = REGISTRY["reefer-pipeline"]
reefer_freight_by_commodity = REGISTRY["reefer-freight-by-commodity"]
reefer_incident_costs = REGISTRY["reefer-incident-costs"]
