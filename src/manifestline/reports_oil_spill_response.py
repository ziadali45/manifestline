"""Reports: oil_spill_response, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "oil-spill-response-pipeline": (
            "incidents_by_state=count:oil_spill_incident.state",
            "oil_spill_skimmer_run_by_skimmer_kind=count:oil_spill_skimmer_run.skimmer_kind",
            "oil_spill_waste_disposal_by_state=count:oil_spill_waste_disposal.state",
        ),
        "oil-spill-response-by-oil-kind": (
            "freight_cents_by_oil_kind=totals:oil_spill_incident.oil_kind:freight_cents:!cancelled",
            "freight_total_cents=money:oil_spill_incident.freight_cents:freight_known",
        ),
        "oil-spill-response-recovery-costs": (
            (
                "completed_oil_spill_skimmer_run_totals="
                "field_totals:oil_spill_skimmer_run(recovered_grams,run_cents):completed"
            ),
            "disposal_cents_by_state=totals:oil_spill_waste_disposal.state:disposal_cents",
        ),
    }
)
oil_spill_response_pipeline = REGISTRY["oil-spill-response-pipeline"]
oil_spill_response_by_oil_kind = REGISTRY["oil-spill-response-by-oil-kind"]
oil_spill_response_recovery_costs = REGISTRY["oil-spill-response-recovery-costs"]
