"""Reports: banana_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "banana-export-logistics-pipeline": (
            "consignments_by_state=count:banana_consignment.state",
            "banana_plantation_lot_by_plantation_name=count:banana_plantation_lot.plantation_name",
            "banana_ripeness_assay_by_state=count:banana_ripeness_assay.state",
        ),
        "banana-export-logistics-by-cultivar-kind": (
            "freight_cents_by_cultivar_kind="
            "totals:banana_consignment.cultivar_kind:freight_cents:!cancelled",
            "freight_total_cents=money:banana_consignment.freight_cents:freight_known",
        ),
        "banana-export-logistics-plantation-lot-costs": (
            "accepted_banana_plantation_lot_totals="
            "field_totals:banana_plantation_lot(fruit_cents,carton_count):accepted",
            "testing_cents_by_state=totals:banana_ripeness_assay.state:testing_cents",
        ),
    }
)
banana_export_logistics_pipeline = REGISTRY["banana-export-logistics-pipeline"]
banana_export_logistics_by_cultivar_kind = REGISTRY["banana-export-logistics-by-cultivar-kind"]
banana_export_logistics_plantation_lot_costs = REGISTRY[
    "banana-export-logistics-plantation-lot-costs"
]
