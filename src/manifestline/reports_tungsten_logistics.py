"""Reports: tungsten_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "tungsten-logistics-pipeline": (
            "consignments_by_state=count:tungsten_consignment.state",
            "tungsten_concentrate_lot_by_mine_name=count:tungsten_concentrate_lot.mine_name",
            "tungsten_assay_certificate_by_state=count:tungsten_assay_certificate.state",
        ),
        "tungsten-logistics-by-concentrate-kind": (
            "freight_cents_by_concentrate_kind="
            "totals:tungsten_consignment.concentrate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:tungsten_consignment.freight_cents:freight_known",
        ),
        "tungsten-logistics-concentrate-lot-costs": (
            "loaded_tungsten_concentrate_lot_totals="
            "field_totals:tungsten_concentrate_lot(lot_cents,drum_count):loaded",
            "assay_cents_by_state=totals:tungsten_assay_certificate.state:assay_cents",
        ),
    }
)
tungsten_logistics_pipeline = REGISTRY["tungsten-logistics-pipeline"]
tungsten_logistics_by_concentrate_kind = REGISTRY["tungsten-logistics-by-concentrate-kind"]
tungsten_logistics_concentrate_lot_costs = REGISTRY["tungsten-logistics-concentrate-lot-costs"]
