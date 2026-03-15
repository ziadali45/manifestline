"""Reports: flax_fibre_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "flax-fibre-logistics-pipeline": (
            "consignments_by_state=count:flax_consignment.state",
            "flax_straw_lot_by_grower_name=count:flax_straw_lot.grower_name",
            "flax_fineness_assay_by_state=count:flax_fineness_assay.state",
        ),
        "flax-fibre-logistics-by-retting-kind": (
            "freight_cents_by_retting_kind="
            "totals:flax_consignment.retting_kind:freight_cents:!cancelled",
            "freight_total_cents=money:flax_consignment.freight_cents:freight_known",
        ),
        "flax-fibre-logistics-straw-lot-costs": (
            "scotched_flax_straw_lot_totals="
            "field_totals:flax_straw_lot(straw_cents,bale_count):scotched",
            "fineness_cents_by_state=totals:flax_fineness_assay.state:fineness_cents",
        ),
    }
)
flax_fibre_logistics_pipeline = REGISTRY["flax-fibre-logistics-pipeline"]
flax_fibre_logistics_by_retting_kind = REGISTRY["flax-fibre-logistics-by-retting-kind"]
flax_fibre_logistics_straw_lot_costs = REGISTRY["flax-fibre-logistics-straw-lot-costs"]
