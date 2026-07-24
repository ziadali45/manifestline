"""Reports: gemstone_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "gemstone-logistics-pipeline": (
            "consignments_by_state=count:gemstone_consignment.state",
            "gemstone_mine_lot_by_mine_name=count:gemstone_mine_lot.mine_name",
            "gemstone_grading_assay_by_state=count:gemstone_grading_assay.state",
        ),
        "gemstone-logistics-by-stone-kind": (
            "freight_cents_by_stone_kind=totals:gemstone_consignment."
            "stone_kind:freight_cents:!cancelled",
            "freight_total_cents=money:gemstone_consignment.freight_cents:freight_known",
        ),
        "gemstone-logistics-mine-lot-costs": (
            "accepted_gemstone_mine_lot_totals="
            "field_totals:gemstone_mine_lot(sorting_cents,parcel_count):accepted",
            "assay_cents_by_state=totals:gemstone_grading_assay.state:assay_cents",
        ),
    }
)
gemstone_logistics_pipeline = REGISTRY["gemstone-logistics-pipeline"]
gemstone_logistics_by_stone_kind = REGISTRY["gemstone-logistics-by-stone-kind"]
gemstone_logistics_mine_lot_costs = REGISTRY["gemstone-logistics-mine-lot-costs"]
