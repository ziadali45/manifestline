"""Reports: molybdenum_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "molybdenum-logistics-pipeline": (
            "consignments_by_state=count:molybdenum_consignment.state",
            "molybdenite_concentrate_lot_by_mine_name=count:molybdenite_concentrate_lot.mine_name",
            "molybdenum_assay_certificate_by_state=count:molybdenum_assay_certificate.state",
        ),
        "molybdenum-logistics-by-product-kind": (
            "freight_cents_by_product_kind="
            "totals:molybdenum_consignment.product_kind:freight_cents:!cancelled",
            "freight_total_cents=money:molybdenum_consignment.freight_cents:freight_known",
        ),
        "molybdenum-logistics-concentrate-lot-costs": (
            "loaded_molybdenite_concentrate_lot_totals="
            "field_totals:molybdenite_concentrate_lot(lot_cents,drum_count):loaded",
            "assay_cents_by_state=totals:molybdenum_assay_certificate.state:assay_cents",
        ),
    }
)
molybdenum_logistics_pipeline = REGISTRY["molybdenum-logistics-pipeline"]
molybdenum_logistics_by_product_kind = REGISTRY["molybdenum-logistics-by-product-kind"]
molybdenum_logistics_concentrate_lot_costs = REGISTRY["molybdenum-logistics-concentrate-lot-costs"]
