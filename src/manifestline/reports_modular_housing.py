"""Reports: modular_housing, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "modular-housing-pipeline": (
            "shipments_by_state=count:modular_home_shipment.state",
            "manifests_by_room=count:modular_module_manifest.room_type",
            "hookups_by_state=count:modular_utility_hookup.state",
        ),
        "modular-housing-by-home-type": (
            "freight_cents_by_home_type=totals:modular_home_shipment.home_type:freight_cents:!cancelled",
            "freight_total_cents=money:modular_home_shipment.freight_cents:freight_known",
        ),
        "modular-housing-set-costs": (
            "set_day_totals=field_totals:modular_set_day_plan(set_cents,crew_count):set",
            "hookup_cents_by_state=totals:modular_utility_hookup.state:hookup_cents",
        ),
    }
)
modular_housing_pipeline = REGISTRY["modular-housing-pipeline"]
modular_housing_by_home_type = REGISTRY["modular-housing-by-home-type"]
modular_housing_set_costs = REGISTRY["modular-housing-set-costs"]
