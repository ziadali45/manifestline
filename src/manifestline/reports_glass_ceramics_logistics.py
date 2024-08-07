"""Reports: glass_ceramics_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "glass-ceramics-logistics-pipeline": (
            "consignments_by_state=count:glass_ceramic_consignment.state",
            "glass_ceramic_crate_pack_by_packing_kind=count:glass_ceramic_crate_pack.packing_kind",
            (
                "glass_ceramic_breakage_inspection_by_state="
                "count:glass_ceramic_breakage_inspection.state"
            ),
        ),
        "glass-ceramics-logistics-by-product-family": (
            (
                "freight_cents_by_product_family="
                "totals:glass_ceramic_consignment.product_family:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:glass_ceramic_consignment.freight_cents:freight_known",
        ),
        "glass-ceramics-logistics-crate-costs": (
            (
                "shipped_glass_ceramic_crate_pack_totals="
                "field_totals:glass_ceramic_crate_pack(packing_cents,crate_count):shipped"
            ),
            (
                "inspection_cents_by_state="
                "totals:glass_ceramic_breakage_inspection.state:inspection_cents"
            ),
        ),
    }
)
glass_ceramics_logistics_pipeline = REGISTRY["glass-ceramics-logistics-pipeline"]
glass_ceramics_logistics_by_product_family = REGISTRY["glass-ceramics-logistics-by-product-family"]
glass_ceramics_logistics_crate_costs = REGISTRY["glass-ceramics-logistics-crate-costs"]
