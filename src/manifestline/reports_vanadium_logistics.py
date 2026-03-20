"""Reports: vanadium_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "vanadium-logistics-pipeline": (
            "consignments_by_state=count:vanadium_consignment.state",
            "vanadium_slag_lot_by_steelworks_name=count:vanadium_slag_lot.steelworks_name",
            "vanadium_assay_certificate_by_state=count:vanadium_assay_certificate.state",
        ),
        "vanadium-logistics-by-product-kind": (
            "freight_cents_by_product_kind="
            "totals:vanadium_consignment.product_kind:freight_cents:!cancelled",
            "freight_total_cents=money:vanadium_consignment.freight_cents:freight_known",
        ),
        "vanadium-logistics-slag-lot-costs": (
            "loaded_vanadium_slag_lot_totals="
            "field_totals:vanadium_slag_lot(lot_cents,drum_count):loaded",
            "assay_cents_by_state=totals:vanadium_assay_certificate.state:assay_cents",
        ),
    }
)
vanadium_logistics_pipeline = REGISTRY["vanadium-logistics-pipeline"]
vanadium_logistics_by_product_kind = REGISTRY["vanadium-logistics-by-product-kind"]
vanadium_logistics_slag_lot_costs = REGISTRY["vanadium-logistics-slag-lot-costs"]
