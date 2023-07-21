"""Reports: customs_transit, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "customs-transit-pipeline",
            (
                ("declarations_by_state", "count", "transit_declaration", "state"),
                ("escorts_by_type", "count", "transit_escort_order", "escort_type"),
                ("guarantees_by_state", "count", "transit_guarantee", "state"),
            ),
        ),
        (
            "customs-transit-duty-by-procedure",
            (
                (
                    "duty_at_risk_cents_by_procedure",
                    "totals",
                    "transit_declaration",
                    "procedure",
                    "duty_at_risk_cents",
                    ("cancelled",),
                ),
                (
                    "duty_at_risk_total_cents",
                    "money",
                    "transit_declaration",
                    "duty_at_risk_cents",
                    "duty_at_risk_known",
                ),
            ),
        ),
        (
            "customs-transit-escort-costs",
            (
                (
                    "completed_escort_totals",
                    "field_totals",
                    "transit_escort_order",
                    ("escort_cents", "officer_count"),
                    ("completed",),
                ),
                (
                    "premium_cents_by_state",
                    "totals",
                    "transit_guarantee",
                    "state",
                    "premium_cents",
                    (),
                ),
            ),
        ),
    )
)
customs_transit_pipeline = REGISTRY["customs-transit-pipeline"]
customs_transit_duty_by_procedure = REGISTRY["customs-transit-duty-by-procedure"]
customs_transit_escort_costs = REGISTRY["customs-transit-escort-costs"]
