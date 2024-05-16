"""Reports: cruise_ship_supply, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cruise-ship-supply-pipeline": (
            "orders_by_state=count:cruise_supply_order.state",
            (
                "cruise_supply_provision_lot_by_storage_zone="
                "count:cruise_supply_provision_lot.storage_zone"
            ),
            "cruise_supply_cold_chain_check_by_state=count:cruise_supply_cold_chain_check.state",
        ),
        "cruise-ship-supply-by-supply-category": (
            (
                "freight_cents_by_supply_category="
                "totals:cruise_supply_order.supply_category:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:cruise_supply_order.freight_cents:freight_known",
        ),
        "cruise-ship-supply-lot-costs": (
            (
                "accepted_cruise_supply_provision_lot_totals="
                "field_totals:cruise_supply_provision_lot(lot_cents,case_count):accepted"
            ),
            "check_cents_by_state=totals:cruise_supply_cold_chain_check.state:check_cents",
        ),
    }
)
cruise_ship_supply_pipeline = REGISTRY["cruise-ship-supply-pipeline"]
cruise_ship_supply_by_supply_category = REGISTRY["cruise-ship-supply-by-supply-category"]
cruise_ship_supply_lot_costs = REGISTRY["cruise-ship-supply-lot-costs"]
