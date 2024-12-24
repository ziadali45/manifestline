"""Reports: ship_recycling_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "ship-recycling-operations-pipeline": (
            "projects_by_state=count:ship_recycling_project.state",
            "ship_recycling_steel_lot_by_steel_form=count:ship_recycling_steel_lot.steel_form",
            "ship_recycling_inventory_by_state=count:ship_recycling_inventory.state",
        ),
        "ship-recycling-operations-by-vessel-kind": (
            (
                "freight_cents_by_vessel_kind="
                "totals:ship_recycling_project.vessel_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:ship_recycling_project.freight_cents:freight_known",
        ),
        "ship-recycling-operations-steel-lot-costs": (
            (
                "shipped_ship_recycling_steel_lot_totals="
                "field_totals:ship_recycling_steel_lot(lot_cents,lot_weight_grams):shipped"
            ),
            "inventory_cents_by_state=totals:ship_recycling_inventory.state:inventory_cents",
        ),
    }
)
ship_recycling_operations_pipeline = REGISTRY["ship-recycling-operations-pipeline"]
ship_recycling_operations_by_vessel_kind = REGISTRY["ship-recycling-operations-by-vessel-kind"]
ship_recycling_operations_steel_lot_costs = REGISTRY["ship-recycling-operations-steel-lot-costs"]
