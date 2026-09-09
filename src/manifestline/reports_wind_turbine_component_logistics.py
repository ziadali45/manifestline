"""Reports: wind_turbine_component_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "wind-turbine-component-logistics-pipeline": (
            "consignments_by_state=count:turbine_component_consignment.state",
            "turbine_component_factory_lot_by_plant_name=count:"
            "turbine_component_factory_lot.plant_name",
            "turbine_component_load_test_by_state=count:turbine_component_load_test.state",
        ),
        "wind-turbine-component-logistics-by-component-kind": (
            "freight_cents_by_component_kind=totals:"
            "turbine_component_consignment.component_kind:freight_cents:!cancelled",
            "freight_total_cents=money:turbine_component_consignment.freight_cents:freight_known",
        ),
        "wind-turbine-component-logistics-factory-lot-costs": (
            "accepted_turbine_component_factory_lot_totals="
            "field_totals:turbine_component_factory_lot(component_cents,piece_count):accepted",
            "testing_cents_by_state=totals:turbine_component_load_test.state:testing_cents",
        ),
    }
)
wind_turbine_component_logistics_pipeline = REGISTRY["wind-turbine-component-logistics-pipeline"]
wind_turbine_component_logistics_by_component_kind = REGISTRY[
    "wind-turbine-component-logistics-by-component-kind"
]
wind_turbine_component_logistics_factory_lot_costs = REGISTRY[
    "wind-turbine-component-logistics-factory-lot-costs"
]
