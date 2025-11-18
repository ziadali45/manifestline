"""Reports: slate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "slate-logistics-pipeline": (
            "consignments_by_state=count:slate_consignment.state",
            "slate_block_lot_by_quarry_name=count:slate_block_lot.quarry_name",
            "slate_flexural_assay_by_state=count:slate_flexural_assay.state",
        ),
        "slate-logistics-by-slate-kind": (
            "freight_cents_by_slate_kind="
            "totals:slate_consignment.slate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:slate_consignment.freight_cents:freight_known",
        ),
        "slate-logistics-block-lot-costs": (
            "trimmed_slate_block_lot_totals="
            "field_totals:slate_block_lot(lot_cents,crate_count):trimmed",
            "assay_cents_by_state=totals:slate_flexural_assay.state:assay_cents",
        ),
    }
)
slate_logistics_pipeline = REGISTRY["slate-logistics-pipeline"]
slate_logistics_by_slate_kind = REGISTRY["slate-logistics-by-slate-kind"]
slate_logistics_block_lot_costs = REGISTRY["slate-logistics-block-lot-costs"]
