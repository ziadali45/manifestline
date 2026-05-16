"""Reports: medical_imaging_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "medical-imaging-logistics-pipeline": (
            "consignments_by_state=count:medical_imaging_consignment.state",
            "medical_imaging_factory_lot_by_factory_name=count:"
            "medical_imaging_factory_lot.factory_name",
            "medical_imaging_phantom_test_by_state=count:medical_imaging_phantom_test.state",
        ),
        "medical-imaging-logistics-by-modality-kind": (
            "freight_cents_by_modality_kind=totals:"
            "medical_imaging_consignment.modality_kind:freight_cents:!cancelled",
            "freight_total_cents=money:medical_imaging_consignment.freight_cents:freight_known",
        ),
        "medical-imaging-logistics-factory-lot-costs": (
            "accepted_medical_imaging_factory_lot_totals="
            "field_totals:medical_imaging_factory_lot(scanner_cents,scanner_count):accepted",
            "testing_cents_by_state=totals:medical_imaging_phantom_test.state:testing_cents",
        ),
    }
)
medical_imaging_logistics_pipeline = REGISTRY["medical-imaging-logistics-pipeline"]
medical_imaging_logistics_by_modality_kind = REGISTRY["medical-imaging-logistics-by-modality-kind"]
medical_imaging_logistics_factory_lot_costs = REGISTRY[
    "medical-imaging-logistics-factory-lot-costs"
]
