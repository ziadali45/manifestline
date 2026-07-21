"""Reports: bullion_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "bullion-logistics-pipeline": (
            "consignments_by_state=count:bullion_consignment.state",
            "bullion_refinery_lot_by_refinery_name=count:bullion_refinery_lot.refinery_name",
            "bullion_fineness_assay_by_state=count:bullion_fineness_assay.state",
        ),
        "bullion-logistics-by-metal-kind": (
            "freight_cents_by_metal_kind=totals:bullion_consignment."
            "metal_kind:freight_cents:!cancelled",
            "freight_total_cents=money:bullion_consignment.freight_cents:freight_known",
        ),
        "bullion-logistics-refinery-lot-costs": (
            "accepted_bullion_refinery_lot_totals="
            "field_totals:bullion_refinery_lot(refining_cents,crate_count):accepted",
            "assay_cents_by_state=totals:bullion_fineness_assay.state:assay_cents",
        ),
    }
)
bullion_logistics_pipeline = REGISTRY["bullion-logistics-pipeline"]
bullion_logistics_by_metal_kind = REGISTRY["bullion-logistics-by-metal-kind"]
bullion_logistics_refinery_lot_costs = REGISTRY["bullion-logistics-refinery-lot-costs"]
