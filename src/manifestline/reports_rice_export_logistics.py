"""Reports: rice_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "rice-export-logistics-pipeline": (
            "shipments_by_state=count:rice_export_shipment.state",
            "lots_by_mill_name=count:rice_milling_lot.mill_name",
            "assays_by_state=count:rice_quality_certificate.state",
        ),
        "rice-export-logistics-by-rice-kind": (
            "by_rice_kind=totals:rice_export_shipment.rice_kind:freight_cents:!cancelled",
            "freight_total_cents=money:rice_export_shipment.freight_cents:freight_known",
        ),
        "rice-export-logistics-lot-costs": (
            "lot_totals=field_totals:rice_milling_lot(milling_cents,bag_count):bagged",
            "assay_cents_by_state=totals:rice_quality_certificate.state:test_cents",
        ),
    }
)
rice_export_logistics_pipeline = REGISTRY["rice-export-logistics-pipeline"]
rice_export_logistics_by_rice_kind = REGISTRY["rice-export-logistics-by-rice-kind"]
rice_export_logistics_lot_costs = REGISTRY["rice-export-logistics-lot-costs"]
