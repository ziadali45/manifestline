"""Reports: transformer_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "transformer-logistics-pipeline": (
            "consignments_by_state=count:power_transformer_consignment.state",
            "power_transformer_factory_lot_by_factory_name=count:"
            "power_transformer_factory_lot.factory_name",
            "power_transformer_dielectric_test_by_state=count:"
            "power_transformer_dielectric_test.state",
        ),
        "transformer-logistics-by-transformer-kind": (
            "freight_cents_by_transformer_kind=totals:"
            "power_transformer_consignment.transformer_kind:freight_cents:!cancelled",
            "freight_total_cents=money:power_transformer_consignment.freight_cents:freight_known",
        ),
        "transformer-logistics-factory-lot-costs": (
            "accepted_power_transformer_factory_lot_totals="
            "field_totals:power_transformer_factory_lot(unit_cents,unit_count):accepted",
            "testing_cents_by_state=totals:power_transformer_dielectric_test.state:testing_cents",
        ),
    }
)
transformer_logistics_pipeline = REGISTRY["transformer-logistics-pipeline"]
transformer_logistics_by_transformer_kind = REGISTRY["transformer-logistics-by-transformer-kind"]
transformer_logistics_factory_lot_costs = REGISTRY["transformer-logistics-factory-lot-costs"]
