"""Reports: fertilizer_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "fertilizer-logistics-pipeline": (
            "consignments_by_state=count:fertilizer_consignment.state",
            (
                "fertilizer_caking_treatment_by_coating_kind="
                "count:fertilizer_caking_treatment.coating_kind"
            ),
            "fertilizer_nutrient_assay_by_state=count:fertilizer_nutrient_assay.state",
        ),
        "fertilizer-logistics-by-product-kind": (
            (
                "freight_cents_by_product_kind="
                "totals:fertilizer_consignment.product_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:fertilizer_consignment.freight_cents:freight_known",
        ),
        "fertilizer-logistics-bagging-costs": (
            (
                "completed_fertilizer_bagging_line_totals="
                "field_totals:fertilizer_bagging_line(bagging_cents,bag_count):completed"
            ),
            "assay_cents_by_state=totals:fertilizer_nutrient_assay.state:assay_cents",
        ),
    }
)
fertilizer_logistics_pipeline = REGISTRY["fertilizer-logistics-pipeline"]
fertilizer_logistics_by_product_kind = REGISTRY["fertilizer-logistics-by-product-kind"]
fertilizer_logistics_bagging_costs = REGISTRY["fertilizer-logistics-bagging-costs"]
