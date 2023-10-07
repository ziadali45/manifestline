"""Reports: cement_aggregates, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cement-aggregates-pipeline": (
            "consignments_by_state=count:cement_consignment.state",
            "silo_allocations_by_state=count:cement_silo_allocation.state",
            "quarry_dispatches_by_state=count:aggregate_quarry_dispatch.state",
        ),
        "cement-aggregates-by-material": (
            "freight_by_material=totals:cement_consignment.material:freight_cents:!cancelled",
            "freight_total_cents=money:cement_consignment.freight_cents:freight_known",
        ),
        "cement-aggregates-silo-costs": (
            (
                "filled_silo_totals=field_totals:cement_silo_allocation("
                "handling_cents,allocated_grams):filled"
            ),
            "dispatch_cents_by_state=totals:aggregate_quarry_dispatch.state:dispatch_cents",
        ),
    }
)
cement_aggregates_pipeline = REGISTRY["cement-aggregates-pipeline"]
cement_aggregates_by_material = REGISTRY["cement-aggregates-by-material"]
cement_aggregates_silo_costs = REGISTRY["cement-aggregates-silo-costs"]
