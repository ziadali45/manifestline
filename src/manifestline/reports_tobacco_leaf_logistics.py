"""Reports: tobacco_leaf_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "tobacco-leaf-logistics-pipeline": (
            "consignments_by_state=count:tobacco_leaf_consignment.state",
            "tobacco_leaf_case_pack_by_grade_name=count:tobacco_leaf_case_pack.grade_name",
            "tobacco_leaf_moisture_test_by_state=count:tobacco_leaf_moisture_test.state",
        ),
        "tobacco-leaf-logistics-by-leaf-kind": (
            (
                "freight_cents_by_leaf_kind="
                "totals:tobacco_leaf_consignment.leaf_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:tobacco_leaf_consignment.freight_cents:freight_known",
        ),
        "tobacco-leaf-logistics-case-pack-costs": (
            (
                "shipped_tobacco_leaf_case_pack_totals="
                "field_totals:tobacco_leaf_case_pack(packing_cents,case_count):shipped"
            ),
            "test_cents_by_state=totals:tobacco_leaf_moisture_test.state:test_cents",
        ),
    }
)
tobacco_leaf_logistics_pipeline = REGISTRY["tobacco-leaf-logistics-pipeline"]
tobacco_leaf_logistics_by_leaf_kind = REGISTRY["tobacco-leaf-logistics-by-leaf-kind"]
tobacco_leaf_logistics_case_pack_costs = REGISTRY["tobacco-leaf-logistics-case-pack-costs"]
