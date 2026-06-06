"""Reports: alumina_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "alumina-logistics-pipeline": (
            "consignments_by_state=count:alumina_consignment.state",
            "alumina_refinery_lot_by_refinery_name=count:alumina_refinery_lot.refinery_name",
            "alumina_purity_assay_by_state=count:alumina_purity_assay.state",
        ),
        "alumina-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind="
            "totals:alumina_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:alumina_consignment.freight_cents:freight_known",
        ),
        "alumina-logistics-refinery-lot-costs": (
            "accepted_alumina_refinery_lot_totals="
            "field_totals:alumina_refinery_lot(lot_cents,bag_count):accepted",
            "assay_cents_by_state=totals:alumina_purity_assay.state:assay_cents",
        ),
    }
)
alumina_logistics_pipeline = REGISTRY["alumina-logistics-pipeline"]
alumina_logistics_by_grade_kind = REGISTRY["alumina-logistics-by-grade-kind"]
alumina_logistics_refinery_lot_costs = REGISTRY["alumina-logistics-refinery-lot-costs"]
