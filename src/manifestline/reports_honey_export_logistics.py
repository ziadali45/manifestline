"""Reports: honey_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "honey-export-logistics-pipeline": (
            "consignments_by_state=count:honey_consignment.state",
            "honey_harvest_lot_by_apiary_name=count:honey_harvest_lot.apiary_name",
            "honey_moisture_assay_by_state=count:honey_moisture_assay.state",
        ),
        "honey-export-logistics-by-honey-kind": (
            "freight_cents_by_honey_kind="
            "totals:honey_consignment.honey_kind:freight_cents:!cancelled",
            "freight_total_cents=money:honey_consignment.freight_cents:freight_known",
        ),
        "honey-export-logistics-harvest-lot-costs": (
            "settled_honey_harvest_lot_totals="
            "field_totals:honey_harvest_lot(lot_cents,frame_count):settled",
            "assay_cents_by_state=totals:honey_moisture_assay.state:assay_cents",
        ),
    }
)
honey_export_logistics_pipeline = REGISTRY["honey-export-logistics-pipeline"]
honey_export_logistics_by_honey_kind = REGISTRY["honey-export-logistics-by-honey-kind"]
honey_export_logistics_harvest_lot_costs = REGISTRY["honey-export-logistics-harvest-lot-costs"]
