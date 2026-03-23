"""Reports: citrus_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "citrus-export-logistics-pipeline": (
            "consignments_by_state=count:citrus_consignment.state",
            "citrus_grove_lot_by_grove_name=count:citrus_grove_lot.grove_name",
            "citrus_brix_assay_by_state=count:citrus_brix_assay.state",
        ),
        "citrus-export-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:citrus_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:citrus_consignment.freight_cents:freight_known",
        ),
        "citrus-export-logistics-grove-lot-costs": (
            "accepted_citrus_grove_lot_totals="
            "field_totals:citrus_grove_lot(fruit_cents,carton_count):accepted",
            "testing_cents_by_state=totals:citrus_brix_assay.state:testing_cents",
        ),
    }
)
citrus_export_logistics_pipeline = REGISTRY["citrus-export-logistics-pipeline"]
citrus_export_logistics_by_variety_kind = REGISTRY["citrus-export-logistics-by-variety-kind"]
citrus_export_logistics_grove_lot_costs = REGISTRY["citrus-export-logistics-grove-lot-costs"]
