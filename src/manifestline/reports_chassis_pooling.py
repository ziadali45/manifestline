"""Reports: chassis_pooling, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "chassis-pooling-pipeline": (
            "agreements_by_state=count:chassis_pool_agreement.state",
            "chassis_pool_unit_by_size_kind=count:chassis_pool_unit.size_kind",
            "chassis_pool_inspection_by_state=count:chassis_pool_inspection.state",
        ),
        "chassis-pooling-by-pool-model": (
            (
                "freight_cents_by_pool_model=totals:chassis_pool_agreement.pool_model"
                ":freight_cents:!cancelled"
            ),
            "freight_total_cents=money:chassis_pool_agreement.freight_cents:freight_known",
        ),
        "chassis-pooling-unit-costs": (
            (
                "available_chassis_pool_unit_totals=field_totals"
                ":chassis_pool_unit(daily_rate_cents,axle_count):available"
            ),
            "inspection_cents_by_state=totals:chassis_pool_inspection.state:inspection_cents",
        ),
    }
)
chassis_pooling_pipeline = REGISTRY["chassis-pooling-pipeline"]
chassis_pooling_by_pool_model = REGISTRY["chassis-pooling-by-pool-model"]
chassis_pooling_unit_costs = REGISTRY["chassis-pooling-unit-costs"]
