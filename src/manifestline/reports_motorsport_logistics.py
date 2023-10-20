"""Reports: motorsport_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "motorsport-logistics-pipeline": (
            "consignments_by_state=count:motorsport_consignment.state",
            "motorsport_tyre_set_by_compound=count:motorsport_tyre_set.compound",
            "motorsport_pit_kit_by_state=count:motorsport_pit_kit.state",
        ),
        "motorsport-logistics-by-series": (
            "freight_cents_by_series=totals:motorsport_consignment.series:freight_cents:!cancelled",
            "freight_total_cents=money:motorsport_consignment.freight_cents:freight_known",
        ),
        "motorsport-logistics-tyre-costs": (
            "fitted_motorsport_tyre_set_totals=field_totals:motorsport_tyre_set(tyre_cents,set_count):fitted",
            "kit_cents_by_state=totals:motorsport_pit_kit.state:kit_cents",
        ),
    }
)
motorsport_logistics_pipeline = REGISTRY["motorsport-logistics-pipeline"]
motorsport_logistics_by_series = REGISTRY["motorsport-logistics-by-series"]
motorsport_logistics_tyre_costs = REGISTRY["motorsport-logistics-tyre-costs"]
