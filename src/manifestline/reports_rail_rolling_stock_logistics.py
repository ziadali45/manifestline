"""Reports: rail_rolling_stock_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "rail-rolling-stock-logistics-pipeline": (
            "consignments_by_state=count:rolling_stock_consignment.state",
            "rolling_stock_works_lot_by_works_name=count:rolling_stock_works_lot.works_name",
            "rolling_stock_brake_test_by_state=count:rolling_stock_brake_test.state",
        ),
        "rail-rolling-stock-logistics-by-vehicle-kind": (
            "freight_cents_by_vehicle_kind=totals:"
            "rolling_stock_consignment.vehicle_kind:freight_cents:!cancelled",
            "freight_total_cents=money:rolling_stock_consignment.freight_cents:freight_known",
        ),
        "rail-rolling-stock-logistics-works-lot-costs": (
            "accepted_rolling_stock_works_lot_totals="
            "field_totals:rolling_stock_works_lot(vehicle_cents,vehicle_count):accepted",
            "testing_cents_by_state=totals:rolling_stock_brake_test.state:testing_cents",
        ),
    }
)
rail_rolling_stock_logistics_pipeline = REGISTRY["rail-rolling-stock-logistics-pipeline"]
rail_rolling_stock_logistics_by_vehicle_kind = REGISTRY[
    "rail-rolling-stock-logistics-by-vehicle-kind"
]
rail_rolling_stock_logistics_works_lot_costs = REGISTRY[
    "rail-rolling-stock-logistics-works-lot-costs"
]
