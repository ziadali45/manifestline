"""Reports: maize_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "maize-export-logistics-pipeline": (
            "shipments_by_state=count:maize_export_shipment.state",
            "maize_elevator_lot_by_elevator_name=count:maize_elevator_lot.elevator_name",
            "maize_quality_assay_by_state=count:maize_quality_assay.state",
        ),
        "maize-export-logistics-by-maize-kind": (
            "freight_cents_by_maize_kind="
            "totals:maize_export_shipment.maize_kind:freight_cents:!cancelled",
            "freight_total_cents=money:maize_export_shipment.freight_cents:freight_known",
        ),
        "maize-export-logistics-elevator-lot-costs": (
            "loaded_maize_elevator_lot_totals="
            "field_totals:maize_elevator_lot(lot_cents,wagon_count):loaded",
            "assay_cents_by_state=totals:maize_quality_assay.state:assay_cents",
        ),
    }
)
maize_export_logistics_pipeline = REGISTRY["maize-export-logistics-pipeline"]
maize_export_logistics_by_maize_kind = REGISTRY["maize-export-logistics-by-maize-kind"]
maize_export_logistics_elevator_lot_costs = REGISTRY["maize-export-logistics-elevator-lot-costs"]
