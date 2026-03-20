"""Reports: hemp_fibre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "hemp-fibre-logistics-pipeline": (
            "consignments_by_state=count:hemp_consignment.state",
            "hemp_stalk_lot_by_grower_name=count:hemp_stalk_lot.grower_name",
            "hemp_thc_assay_by_state=count:hemp_thc_assay.state",
        ),
        "hemp-fibre-logistics-by-cultivar-kind": (
            "freight_cents_by_cultivar_kind="
            "totals:hemp_consignment.cultivar_kind:freight_cents:!cancelled",
            "freight_total_cents=money:hemp_consignment.freight_cents:freight_known",
        ),
        "hemp-fibre-logistics-stalk-lot-costs": (
            "decorticated_hemp_stalk_lot_totals="
            "field_totals:hemp_stalk_lot(stalk_cents,bale_count):decorticated",
            "lab_cents_by_state=totals:hemp_thc_assay.state:lab_cents",
        ),
    }
)
hemp_fibre_logistics_pipeline = REGISTRY["hemp-fibre-logistics-pipeline"]
hemp_fibre_logistics_by_cultivar_kind = REGISTRY["hemp-fibre-logistics-by-cultivar-kind"]
hemp_fibre_logistics_stalk_lot_costs = REGISTRY["hemp-fibre-logistics-stalk-lot-costs"]
