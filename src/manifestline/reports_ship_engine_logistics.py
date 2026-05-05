"""Reports: ship_engine_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "ship-engine-logistics-pipeline": (
            "consignments_by_state=count:ship_engine_consignment.state",
            "ship_engine_works_lot_by_works_name=count:ship_engine_works_lot.works_name",
            "ship_engine_test_bed_run_by_state=count:ship_engine_test_bed_run.state",
        ),
        "ship-engine-logistics-by-engine-kind": (
            "freight_cents_by_engine_kind=totals:"
            "ship_engine_consignment.engine_kind:freight_cents:!cancelled",
            "freight_total_cents=money:ship_engine_consignment.freight_cents:freight_known",
        ),
        "ship-engine-logistics-works-lot-costs": (
            "accepted_ship_engine_works_lot_totals="
            "field_totals:ship_engine_works_lot(engine_cents,engine_count):accepted",
            "testing_cents_by_state=totals:ship_engine_test_bed_run.state:testing_cents",
        ),
    }
)
ship_engine_logistics_pipeline = REGISTRY["ship-engine-logistics-pipeline"]
ship_engine_logistics_by_engine_kind = REGISTRY["ship-engine-logistics-by-engine-kind"]
ship_engine_logistics_works_lot_costs = REGISTRY["ship-engine-logistics-works-lot-costs"]
