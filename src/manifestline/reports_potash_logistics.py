"""Reports: potash_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "potash-logistics-pipeline": (
            "consignments_by_state=count:potash_consignment.state",
            "potash_granular_lot_by_mine_name=count:potash_granular_lot.mine_name",
            "potash_k2o_assay_by_state=count:potash_k2o_assay.state",
        ),
        "potash-logistics-by-potash-kind": (
            (
                "freight_cents_by_potash_kind="
                "totals:potash_consignment.potash_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:potash_consignment.freight_cents:freight_known",
        ),
        "potash-logistics-potash-granular-lot-costs": (
            (
                "shipped_potash_granular_lot_totals="
                "field_totals:potash_granular_lot(lot_cents,wagon_count):shipped"
            ),
            "test_cents_by_state=totals:potash_k2o_assay.state:test_cents",
        ),
    }
)
potash_logistics_pipeline = REGISTRY["potash-logistics-pipeline"]
potash_logistics_by_potash_kind = REGISTRY["potash-logistics-by-potash-kind"]
potash_logistics_potash_granular_lot_costs = REGISTRY["potash-logistics-potash-granular-lot-costs"]
