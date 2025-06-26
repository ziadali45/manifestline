"""Reports: jute_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "jute-logistics-pipeline": (
            "consignments_by_state=count:jute_consignment.state",
            "jute_fibre_lot_by_supplier_name=count:jute_fibre_lot.supplier_name",
            "jute_moisture_assay_by_state=count:jute_moisture_assay.state",
        ),
        "jute-logistics-by-fibre-kind": (
            "freight_cents_by_fibre_kind="
            "totals:jute_consignment.fibre_kind:freight_cents:!cancelled",
            "freight_total_cents=money:jute_consignment.freight_cents:freight_known",
        ),
        "jute-logistics-fibre-lot-costs": (
            "spun_jute_fibre_lot_totals=field_totals:jute_fibre_lot(lot_cents,bale_count):spun",
            "assay_cents_by_state=totals:jute_moisture_assay.state:assay_cents",
        ),
    }
)
jute_logistics_pipeline = REGISTRY["jute-logistics-pipeline"]
jute_logistics_by_fibre_kind = REGISTRY["jute-logistics-by-fibre-kind"]
jute_logistics_fibre_lot_costs = REGISTRY["jute-logistics-fibre-lot-costs"]
