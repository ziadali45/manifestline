"""Reports: graphite_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "graphite-logistics-pipeline": (
            "consignments_by_state=count:graphite_consignment.state",
            "graphite_flake_lot_by_mine_name=count:graphite_flake_lot.mine_name",
            "graphite_carbon_assay_by_state=count:graphite_carbon_assay.state",
        ),
        "graphite-logistics-by-graphite-kind": (
            (
                "freight_cents_by_graphite_kind="
                "totals:graphite_consignment.graphite_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:graphite_consignment.freight_cents:freight_known",
        ),
        "graphite-logistics-graphite-flake-lot-costs": (
            (
                "shipped_graphite_flake_lot_totals="
                "field_totals:graphite_flake_lot(lot_cents,bag_count):shipped"
            ),
            "test_cents_by_state=totals:graphite_carbon_assay.state:test_cents",
        ),
    }
)
graphite_logistics_pipeline = REGISTRY["graphite-logistics-pipeline"]
graphite_logistics_by_graphite_kind = REGISTRY["graphite-logistics-by-graphite-kind"]
graphite_logistics_graphite_flake_lot_costs = REGISTRY[
    "graphite-logistics-graphite-flake-lot-costs"
]
