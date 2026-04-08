"""Reports: grape_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "grape-export-logistics-pipeline": (
            "consignments_by_state=count:grape_consignment.state",
            "grape_vineyard_lot_by_vineyard_name=count:grape_vineyard_lot.vineyard_name",
            "grape_brix_assay_by_state=count:grape_brix_assay.state",
        ),
        "grape-export-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:grape_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:grape_consignment.freight_cents:freight_known",
        ),
        "grape-export-logistics-vineyard-lot-costs": (
            "accepted_grape_vineyard_lot_totals="
            "field_totals:grape_vineyard_lot(fruit_cents,carton_count):accepted",
            "testing_cents_by_state=totals:grape_brix_assay.state:testing_cents",
        ),
    }
)
grape_export_logistics_pipeline = REGISTRY["grape-export-logistics-pipeline"]
grape_export_logistics_by_variety_kind = REGISTRY["grape-export-logistics-by-variety-kind"]
grape_export_logistics_vineyard_lot_costs = REGISTRY["grape-export-logistics-vineyard-lot-costs"]
