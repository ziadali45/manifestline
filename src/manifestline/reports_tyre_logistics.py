"""Reports: tyre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "tyre-logistics-pipeline": (
            "consignments_by_state=count:tyre_consignment.state",
            "tyre_batch_inspection_by_method=count:tyre_batch_inspection.method",
            "tyre_warranty_claim_by_state=count:tyre_warranty_claim.state",
        ),
        "tyre-logistics-by-tyre-class": (
            "freight_cents_by_tyre_class=totals:tyre_consignment.tyre_class:"
            "freight_cents:!cancelled",
            "freight_total_cents=money:tyre_consignment.freight_cents:freight_known",
        ),
        "tyre-logistics-inspection-costs": (
            "passed_tyre_batch_inspection_totals=field_totals:"
            "tyre_batch_inspection(inspection_cents,sample_count):passed",
            "claim_cents_by_state=totals:tyre_warranty_claim.state:claim_cents",
        ),
    }
)
tyre_logistics_pipeline = REGISTRY["tyre-logistics-pipeline"]
tyre_logistics_by_tyre_class = REGISTRY["tyre-logistics-by-tyre-class"]
tyre_logistics_inspection_costs = REGISTRY["tyre-logistics-inspection-costs"]
