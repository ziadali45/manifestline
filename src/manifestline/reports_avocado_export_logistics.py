"""Reports: avocado_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "avocado-export-logistics-pipeline": (
            "consignments_by_state=count:avocado_consignment.state",
            "avocado_orchard_lot_by_orchard_name=count:avocado_orchard_lot.orchard_name",
            "avocado_dry_matter_assay_by_state=count:avocado_dry_matter_assay.state",
        ),
        "avocado-export-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:avocado_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:avocado_consignment.freight_cents:freight_known",
        ),
        "avocado-export-logistics-orchard-lot-costs": (
            "accepted_avocado_orchard_lot_totals="
            "field_totals:avocado_orchard_lot(fruit_cents,tray_count):accepted",
            "testing_cents_by_state=totals:avocado_dry_matter_assay.state:testing_cents",
        ),
    }
)
avocado_export_logistics_pipeline = REGISTRY["avocado-export-logistics-pipeline"]
avocado_export_logistics_by_variety_kind = REGISTRY["avocado-export-logistics-by-variety-kind"]
avocado_export_logistics_orchard_lot_costs = REGISTRY["avocado-export-logistics-orchard-lot-costs"]
