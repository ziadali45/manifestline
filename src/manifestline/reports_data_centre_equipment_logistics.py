"""Reports: data_centre_equipment_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "data-centre-equipment-logistics-pipeline": (
            "consignments_by_state=count:data_centre_consignment.state",
            "data_centre_factory_lot_by_factory_name=count:data_centre_factory_lot.factory_name",
            "data_centre_burn_in_test_by_state=count:data_centre_burn_in_test.state",
        ),
        "data-centre-equipment-logistics-by-equipment-kind": (
            "freight_cents_by_equipment_kind=totals:"
            "data_centre_consignment.equipment_kind:freight_cents:!cancelled",
            "freight_total_cents=money:data_centre_consignment.freight_cents:freight_known",
        ),
        "data-centre-equipment-logistics-factory-lot-costs": (
            "accepted_data_centre_factory_lot_totals="
            "field_totals:data_centre_factory_lot(equipment_cents,rack_count):accepted",
            "testing_cents_by_state=totals:data_centre_burn_in_test.state:testing_cents",
        ),
    }
)
data_centre_equipment_logistics_pipeline = REGISTRY["data-centre-equipment-logistics-pipeline"]
data_centre_equipment_logistics_by_equipment_kind = REGISTRY[
    "data-centre-equipment-logistics-by-equipment-kind"
]
data_centre_equipment_logistics_factory_lot_costs = REGISTRY[
    "data-centre-equipment-logistics-factory-lot-costs"
]
