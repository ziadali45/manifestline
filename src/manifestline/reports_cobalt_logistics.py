"""Reports: cobalt_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "cobalt-logistics-pipeline": (
            "consignments_by_state=count:cobalt_consignment.state",
            "cobalt_feed_lot_by_plant_name=count:cobalt_feed_lot.plant_name",
            "cobalt_assay_certificate_by_state=count:cobalt_assay_certificate.state",
        ),
        "cobalt-logistics-by-product-kind": (
            "freight_cents_by_product_kind="
            "totals:cobalt_consignment.product_kind:freight_cents:!cancelled",
            "freight_total_cents=money:cobalt_consignment.freight_cents:freight_known",
        ),
        "cobalt-logistics-feed-lot-costs": (
            "loaded_cobalt_feed_lot_totals="
            "field_totals:cobalt_feed_lot(lot_cents,drum_count):loaded",
            "assay_cents_by_state=totals:cobalt_assay_certificate.state:assay_cents",
        ),
    }
)
cobalt_logistics_pipeline = REGISTRY["cobalt-logistics-pipeline"]
cobalt_logistics_by_product_kind = REGISTRY["cobalt-logistics-by-product-kind"]
cobalt_logistics_feed_lot_costs = REGISTRY["cobalt-logistics-feed-lot-costs"]
