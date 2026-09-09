"""Reports: watch_jewellery_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "watch-jewellery-logistics-pipeline": (
            "consignments_by_state=count:watch_jewellery_consignment.state",
            "watch_jewellery_atelier_lot_by_atelier_name="
            "count:watch_jewellery_atelier_lot.atelier_name",
            "watch_jewellery_authenticity_assay_by_state="
            "count:watch_jewellery_authenticity_assay.state",
        ),
        "watch-jewellery-logistics-by-piece-kind": (
            "freight_cents_by_piece_kind=totals:watch_jewellery_consignment."
            "piece_kind:freight_cents:!cancelled",
            "freight_total_cents=money:watch_jewellery_consignment.freight_cents:freight_known",
        ),
        "watch-jewellery-logistics-atelier-lot-costs": (
            "accepted_watch_jewellery_atelier_lot_totals="
            "field_totals:watch_jewellery_atelier_lot(inspection_cents,box_count):accepted",
            "assay_cents_by_state=totals:watch_jewellery_authenticity_assay.state:assay_cents",
        ),
    }
)
watch_jewellery_logistics_pipeline = REGISTRY["watch-jewellery-logistics-pipeline"]
watch_jewellery_logistics_by_piece_kind = REGISTRY["watch-jewellery-logistics-by-piece-kind"]
watch_jewellery_logistics_atelier_lot_costs = REGISTRY[
    "watch-jewellery-logistics-atelier-lot-costs"
]
