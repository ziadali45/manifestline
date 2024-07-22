"""Reports: plastic_resin_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "plastic-resin-logistics-pipeline": (
            "consignments_by_state=count:resin_consignment.state",
            (
                "resin_recycled_content_claim_by_claim_kind="
                "count:resin_recycled_content_claim.claim_kind"
            ),
            "resin_contamination_check_by_state=count:resin_contamination_check.state",
        ),
        "plastic-resin-logistics-by-polymer-kind": (
            (
                "freight_cents_by_polymer_kind="
                "totals:resin_consignment.polymer_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:resin_consignment.freight_cents:freight_known",
        ),
        "plastic-resin-logistics-bagging-costs": (
            (
                "completed_resin_bagging_run_totals="
                "field_totals:resin_bagging_run(bagging_cents,bag_count):completed"
            ),
            "check_cents_by_state=totals:resin_contamination_check.state:check_cents",
        ),
    }
)
plastic_resin_logistics_pipeline = REGISTRY["plastic-resin-logistics-pipeline"]
plastic_resin_logistics_by_polymer_kind = REGISTRY["plastic-resin-logistics-by-polymer-kind"]
plastic_resin_logistics_bagging_costs = REGISTRY["plastic-resin-logistics-bagging-costs"]
