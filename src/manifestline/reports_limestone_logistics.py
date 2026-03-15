"""Reports: limestone_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "limestone-logistics-pipeline": (
            "consignments_by_state=count:limestone_consignment.state",
            "limestone_quarry_lot_by_quarry_name=count:limestone_quarry_lot.quarry_name",
            "limestone_purity_assay_by_state=count:limestone_purity_assay.state",
        ),
        "limestone-logistics-by-limestone-kind": (
            "freight_cents_by_limestone_kind="
            "totals:limestone_consignment.limestone_kind:freight_cents:!cancelled",
            "freight_total_cents=money:limestone_consignment.freight_cents:freight_known",
        ),
        "limestone-logistics-quarry-lot-costs": (
            "screened_limestone_quarry_lot_totals="
            "field_totals:limestone_quarry_lot(lot_cents,wagon_count):screened",
            "assay_cents_by_state=totals:limestone_purity_assay.state:assay_cents",
        ),
    }
)
limestone_logistics_pipeline = REGISTRY["limestone-logistics-pipeline"]
limestone_logistics_by_limestone_kind = REGISTRY["limestone-logistics-by-limestone-kind"]
limestone_logistics_quarry_lot_costs = REGISTRY["limestone-logistics-quarry-lot-costs"]
