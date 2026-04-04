"""Reports: pineapple_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "pineapple-export-logistics-pipeline": (
            "consignments_by_state=count:pineapple_consignment.state",
            "pineapple_field_lot_by_field_name=count:pineapple_field_lot.field_name",
            "pineapple_brix_assay_by_state=count:pineapple_brix_assay.state",
        ),
        "pineapple-export-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:pineapple_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:pineapple_consignment.freight_cents:freight_known",
        ),
        "pineapple-export-logistics-field-lot-costs": (
            "accepted_pineapple_field_lot_totals="
            "field_totals:pineapple_field_lot(fruit_cents,carton_count):accepted",
            "testing_cents_by_state=totals:pineapple_brix_assay.state:testing_cents",
        ),
    }
)
pineapple_export_logistics_pipeline = REGISTRY["pineapple-export-logistics-pipeline"]
pineapple_export_logistics_by_variety_kind = REGISTRY["pineapple-export-logistics-by-variety-kind"]
pineapple_export_logistics_field_lot_costs = REGISTRY["pineapple-export-logistics-field-lot-costs"]
