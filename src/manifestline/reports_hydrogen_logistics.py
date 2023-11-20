"""Reports: hydrogen_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "hydrogen-logistics-pipeline": (
            "consignments_by_state=count:hydrogen_consignment.state",
            "hydrogen_cylinder_bundle_by_valve_kind=count:hydrogen_cylinder_bundle.valve_kind",
            "hydrogen_leak_test_by_state=count:hydrogen_leak_test.state",
        ),
        "hydrogen-logistics-by-carrier-form": (
            "freight_cents_by_carrier_form=totals:hydrogen_consignment.carrier_form:freight_cents:!cancelled",
            "freight_total_cents=money:hydrogen_consignment.freight_cents:freight_known",
        ),
        "hydrogen-logistics-bundle-costs": (
            "shipped_hydrogen_cylinder_bundle_totals=field_totals:hydrogen_cylinder_bundle(bundle_cents,cylinder_count):shipped",
            "test_cents_by_state=totals:hydrogen_leak_test.state:test_cents",
        ),
    }
)
hydrogen_logistics_pipeline = REGISTRY["hydrogen-logistics-pipeline"]
hydrogen_logistics_by_carrier_form = REGISTRY["hydrogen-logistics-by-carrier-form"]
hydrogen_logistics_bundle_costs = REGISTRY["hydrogen-logistics-bundle-costs"]
