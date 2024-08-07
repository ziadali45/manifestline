"""Reports: canal_transit_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "canal-transit-operations-pipeline": (
            "bookings_by_state=count:canal_transit_booking.state",
            (
                "canal_transit_pilot_assignment_by_pilot_grade=count:"
                "canal_transit_pilot_assignment.pilot_grade"
            ),
            "canal_transit_draft_survey_by_state=count:canal_transit_draft_survey.state",
        ),
        "canal-transit-operations-by-vessel-kind": (
            (
                "freight_cents_by_vessel_kind=totals:"
                "canal_transit_booking.vessel_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:canal_transit_booking.freight_cents:freight_known",
        ),
        "canal-transit-operations-pilot-costs": (
            (
                "completed_canal_transit_pilot_assignment_totals=field_totals:"
                "canal_transit_pilot_assignment(pilotage_cents,pilot_count):completed"
            ),
            "survey_cents_by_state=totals:canal_transit_draft_survey.state:survey_cents",
        ),
    }
)
canal_transit_operations_pipeline = REGISTRY["canal-transit-operations-pipeline"]
canal_transit_operations_by_vessel_kind = REGISTRY["canal-transit-operations-by-vessel-kind"]
canal_transit_operations_pilot_costs = REGISTRY["canal-transit-operations-pilot-costs"]
