"""Reports: tea_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "tea-export-logistics-pipeline": (
            "consignments_by_state=count:tea_consignment.state",
            "tea_garden_lot_by_garden_name=count:tea_garden_lot.garden_name",
            "tea_tasting_assay_by_state=count:tea_tasting_assay.state",
        ),
        "tea-export-logistics-by-leaf-kind": (
            "freight_cents_by_leaf_kind=totals:tea_consignment.leaf_kind:freight_cents:!cancelled",
            "freight_total_cents=money:tea_consignment.freight_cents:freight_known",
        ),
        "tea-export-logistics-garden-lot-costs": (
            "accepted_tea_garden_lot_totals="
            "field_totals:tea_garden_lot(leaf_cents,chest_count):accepted",
            "tasting_cents_by_state=totals:tea_tasting_assay.state:tasting_cents",
        ),
    }
)
tea_export_logistics_pipeline = REGISTRY["tea-export-logistics-pipeline"]
tea_export_logistics_by_leaf_kind = REGISTRY["tea-export-logistics-by-leaf-kind"]
tea_export_logistics_garden_lot_costs = REGISTRY["tea-export-logistics-garden-lot-costs"]
