"""Reports: sisal_fibre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sisal-fibre-logistics-pipeline": (
            "consignments_by_state=count:sisal_consignment.state",
            "sisal_leaf_lot_by_estate_name=count:sisal_leaf_lot.estate_name",
            "sisal_tensile_assay_by_state=count:sisal_tensile_assay.state",
        ),
        "sisal-fibre-logistics-by-grade-kind": (
            "freight_cents_by_grade_kind="
            "totals:sisal_consignment.grade_kind:freight_cents:!cancelled",
            "freight_total_cents=money:sisal_consignment.freight_cents:freight_known",
        ),
        "sisal-fibre-logistics-leaf-lot-costs": (
            "brushed_sisal_leaf_lot_totals="
            "field_totals:sisal_leaf_lot(leaf_cents,bale_count):brushed",
            "tensile_cents_by_state=totals:sisal_tensile_assay.state:tensile_cents",
        ),
    }
)
sisal_fibre_logistics_pipeline = REGISTRY["sisal-fibre-logistics-pipeline"]
sisal_fibre_logistics_by_grade_kind = REGISTRY["sisal-fibre-logistics-by-grade-kind"]
sisal_fibre_logistics_leaf_lot_costs = REGISTRY["sisal-fibre-logistics-leaf-lot-costs"]
