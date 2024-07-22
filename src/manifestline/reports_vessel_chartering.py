"""Reports: vessel_chartering, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "vessel-chartering-pipeline": (
            "fixtures_by_state=count:vessel_charter_fixture.state",
            "vessel_charter_offhire_event_by_cause=count:vessel_charter_offhire_event.cause",
            (
                "vessel_charter_redelivery_survey_by_state=count"
                ":vessel_charter_redelivery_survey.state"
            ),
        ),
        "vessel-chartering-by-charter-kind": (
            (
                "freight_cents_by_charter_kind=totals:vessel_charter_fixture.charter_kind"
                ":freight_cents:!cancelled"
            ),
            "freight_total_cents=money:vessel_charter_fixture.freight_cents:freight_known",
        ),
        "vessel-chartering-hire-costs": (
            (
                "paid_vessel_charter_hire_statement_totals=field_totals"
                ":vessel_charter_hire_statement(hire_cents,hire_day_count):paid"
            ),
            (
                "redelivery_cents_by_state=totals:vessel_charter_redelivery_survey.state"
                ":redelivery_cents"
            ),
        ),
    }
)
vessel_chartering_pipeline = REGISTRY["vessel-chartering-pipeline"]
vessel_chartering_by_charter_kind = REGISTRY["vessel-chartering-by-charter-kind"]
vessel_chartering_hire_costs = REGISTRY["vessel-chartering-hire-costs"]
