"""Reports: pilotage, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "pilotage-pipeline",
            (
                ("assignments_by_state", "count", "pilotage_assignment", "state"),
                ("boardings_by_state", "count", "pilot_boarding", "state"),
                (
                    "incidents_by_kind",
                    "count",
                    "pilot_incident_report",
                    "incident_kind",
                ),
            ),
        ),
        (
            "pilotage-fees-by-port",
            (
                (
                    "pilotage_cents_by_port",
                    "totals",
                    "pilotage_assignment",
                    "port_name",
                    "pilotage_cents",
                    ("cancelled",),
                ),
                (
                    "pilotage_total_cents",
                    "money",
                    "pilotage_assignment",
                    "pilotage_cents",
                    "pilotage_known",
                ),
            ),
        ),
        (
            "pilotage-costs",
            (
                (
                    "boarded_launch_totals",
                    "field_totals",
                    "pilot_boarding",
                    ("launch_cents", "boarding_minutes"),
                    ("boarded",),
                ),
                (
                    "incident_cents_by_state",
                    "totals",
                    "pilot_incident_report",
                    "state",
                    "damage_cents",
                    (),
                ),
            ),
        ),
    )
)
pilotage_pipeline = REGISTRY["pilotage-pipeline"]
pilotage_fees_by_port = REGISTRY["pilotage-fees-by-port"]
pilotage_costs = REGISTRY["pilotage-costs"]
