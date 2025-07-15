"""Reports: quinoa_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "quinoa-export-logistics-pipeline": (
            "consignments_by_state=count:quinoa_consignment.state",
            "quinoa_harvest_lot_by_supplier_name=count:quinoa_harvest_lot.supplier_name",
            "quinoa_moisture_assay_by_state=count:quinoa_moisture_assay.state",
        ),
        "quinoa-export-logistics-by-seed-kind": (
            "freight_cents_by_seed_kind="
            "totals:quinoa_consignment.seed_kind:freight_cents:!cancelled",
            "freight_total_cents=money:quinoa_consignment.freight_cents:freight_known",
        ),
        "quinoa-export-logistics-harvest-lot-costs": (
            "polished_quinoa_harvest_lot_totals="
            "field_totals:quinoa_harvest_lot(lot_cents,bag_count):polished",
            "assay_cents_by_state=totals:quinoa_moisture_assay.state:assay_cents",
        ),
    }
)
quinoa_export_logistics_pipeline = REGISTRY["quinoa-export-logistics-pipeline"]
quinoa_export_logistics_by_seed_kind = REGISTRY["quinoa-export-logistics-by-seed-kind"]
quinoa_export_logistics_harvest_lot_costs = REGISTRY["quinoa-export-logistics-harvest-lot-costs"]
