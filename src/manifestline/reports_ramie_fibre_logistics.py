"""Reports: ramie_fibre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "ramie-fibre-logistics-pipeline": (
            "consignments_by_state=count:ramie_consignment.state",
            "ramie_ribbon_lot_by_grower_name=count:ramie_ribbon_lot.grower_name",
            "ramie_gum_assay_by_state=count:ramie_gum_assay.state",
        ),
        "ramie-fibre-logistics-by-cultivar-kind": (
            "freight_cents_by_cultivar_kind="
            "totals:ramie_consignment.cultivar_kind:freight_cents:!cancelled",
            "freight_total_cents=money:ramie_consignment.freight_cents:freight_known",
        ),
        "ramie-fibre-logistics-ribbon-lot-costs": (
            "degummed_ramie_ribbon_lot_totals="
            "field_totals:ramie_ribbon_lot(ribbon_cents,bale_count):degummed",
            "gum_testing_cents_by_state=totals:ramie_gum_assay.state:gum_testing_cents",
        ),
    }
)
ramie_fibre_logistics_pipeline = REGISTRY["ramie-fibre-logistics-pipeline"]
ramie_fibre_logistics_by_cultivar_kind = REGISTRY["ramie-fibre-logistics-by-cultivar-kind"]
ramie_fibre_logistics_ribbon_lot_costs = REGISTRY["ramie-fibre-logistics-ribbon-lot-costs"]
