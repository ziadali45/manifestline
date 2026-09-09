"""Reports: bitumen_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "bitumen-logistics-pipeline": (
            "consignments_by_state=count:bitumen_consignment.state",
            "bitumen_refinery_lot_by_refinery_name=count:bitumen_refinery_lot.refinery_name",
            "bitumen_penetration_assay_by_state=count:bitumen_penetration_assay.state",
        ),
        "bitumen-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind="
            "totals:bitumen_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:bitumen_consignment.freight_cents:freight_known",
        ),
        "bitumen-logistics-refinery-lot-costs": (
            "accepted_bitumen_refinery_lot_totals="
            "field_totals:bitumen_refinery_lot(lot_cents,drum_count):accepted",
            "assay_cents_by_state=totals:bitumen_penetration_assay.state:assay_cents",
        ),
    }
)
bitumen_logistics_pipeline = REGISTRY["bitumen-logistics-pipeline"]
bitumen_logistics_by_grade_kind = REGISTRY["bitumen-logistics-by-grade-kind"]
bitumen_logistics_refinery_lot_costs = REGISTRY["bitumen-logistics-refinery-lot-costs"]
