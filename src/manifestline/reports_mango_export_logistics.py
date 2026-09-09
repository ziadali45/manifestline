"""Reports: mango_export_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "mango-export-logistics-pipeline": (
            "consignments_by_state=count:mango_consignment.state",
            "mango_orchard_lot_by_orchard_name=count:mango_orchard_lot.orchard_name",
            "mango_brix_assay_by_state=count:mango_brix_assay.state",
        ),
        "mango-export-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:mango_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:mango_consignment.freight_cents:freight_known",
        ),
        "mango-export-logistics-orchard-lot-costs": (
            "accepted_mango_orchard_lot_totals="
            "field_totals:mango_orchard_lot(fruit_cents,carton_count):accepted",
            "testing_cents_by_state=totals:mango_brix_assay.state:testing_cents",
        ),
    }
)
mango_export_logistics_pipeline = REGISTRY["mango-export-logistics-pipeline"]
mango_export_logistics_by_variety_kind = REGISTRY["mango-export-logistics-by-variety-kind"]
mango_export_logistics_orchard_lot_costs = REGISTRY["mango-export-logistics-orchard-lot-costs"]
