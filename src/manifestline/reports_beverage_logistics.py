"""Reports: beverage_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "beverage-logistics-pipeline": (
            "consignments_by_state=count:beverage_consignment.state",
            "beverage_keg_pool_by_keg_kind=count:beverage_keg_pool.keg_kind",
            "beverage_bottle_inspection_by_state=count:beverage_bottle_inspection.state",
        ),
        "beverage-logistics-by-beverage-kind": (
            "freight_cents_by_beverage_kind=totals:"
            "beverage_consignment.beverage_kind:freight_cents:!cancelled",
            "freight_total_cents=money:beverage_consignment.freight_cents:freight_known",
        ),
        "beverage-logistics-keg-costs": (
            "dispatched_beverage_keg_pool_totals=field_totals:"
            "beverage_keg_pool(deposit_cents,keg_count):dispatched",
            "inspection_cents_by_state=totals:beverage_bottle_inspection.state:inspection_cents",
        ),
    }
)
beverage_logistics_pipeline = REGISTRY["beverage-logistics-pipeline"]
beverage_logistics_by_beverage_kind = REGISTRY["beverage-logistics-by-beverage-kind"]
beverage_logistics_keg_costs = REGISTRY["beverage-logistics-keg-costs"]
