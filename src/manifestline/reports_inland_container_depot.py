"""Reports: inland_container_depot, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "inland-container-depot-pipeline": (
            "consignments_by_state=count:inland_depot_consignment.state",
            "inland_depot_lift_by_crane_kind=count:inland_depot_lift.crane_kind",
            "inland_depot_customs_hold_by_state=count:inland_depot_customs_hold.state",
        ),
        "inland-container-depot-by-container-kind": (
            (
                "freight_cents_by_container_kind=totals:inland_depot_consignment.container_kind"
                ":freight_cents:!cancelled"
            ),
            "freight_total_cents=money:inland_depot_consignment.freight_cents:freight_known",
        ),
        "inland-container-depot-lift-costs": (
            (
                "completed_inland_depot_lift_totals=field_totals"
                ":inland_depot_lift(lift_cents,lift_count):completed"
            ),
            "hold_cents_by_state=totals:inland_depot_customs_hold.state:hold_cents",
        ),
    }
)
inland_container_depot_pipeline = REGISTRY["inland-container-depot-pipeline"]
inland_container_depot_by_container_kind = REGISTRY["inland-container-depot-by-container-kind"]
inland_container_depot_lift_costs = REGISTRY["inland-container-depot-lift-costs"]
