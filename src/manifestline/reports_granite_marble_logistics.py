"""Reports: granite_marble_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "granite-marble-logistics-pipeline": (
            "consignments_by_state=count:stone_consignment.state",
            "stone_slab_crate_by_finish=count:stone_slab_crate.finish",
            "stone_slab_inspection_by_state=count:stone_slab_inspection.state",
        ),
        "granite-marble-logistics-by-stone-kind": (
            (
                "freight_cents_by_stone_kind="
                "totals:stone_consignment.stone_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:stone_consignment.freight_cents:freight_known",
        ),
        "granite-marble-logistics-crate-costs": (
            (
                "shipped_stone_slab_crate_totals="
                "field_totals:stone_slab_crate(crating_cents,slab_count):shipped"
            ),
            "inspection_cents_by_state=totals:stone_slab_inspection.state:inspection_cents",
        ),
    }
)
granite_marble_logistics_pipeline = REGISTRY["granite-marble-logistics-pipeline"]
granite_marble_logistics_by_stone_kind = REGISTRY["granite-marble-logistics-by-stone-kind"]
granite_marble_logistics_crate_costs = REGISTRY["granite-marble-logistics-crate-costs"]
