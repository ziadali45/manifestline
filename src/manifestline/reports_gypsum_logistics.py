"""Reports: gypsum_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "gypsum-logistics-pipeline": (
            "consignments_by_state=count:gypsum_consignment.state",
            "quarry_lot_by_quarry_name=count:gypsum_quarry_lot.quarry_name",
            "purity_assays_by_state=count:gypsum_purity_assay.state",
        ),
        "gypsum-logistics-by-gypsum-kind": (
            "freight_cents_by_gypsum_kind=totals:gypsum_consignment.gypsum_kind:freight_cents:!cancelled",
            "freight_total_cents=money:gypsum_consignment.freight_cents:freight_known",
        ),
        "gypsum-logistics-quarry-lot-costs": (
            "loaded_quarry_lot_totals=field_totals:gypsum_quarry_lot(lot_cents,wagon_count):loaded",
            "assay_cents_by_state=totals:gypsum_purity_assay.state:assay_cents",
        ),
    }
)
gypsum_logistics_pipeline = REGISTRY["gypsum-logistics-pipeline"]
gypsum_logistics_by_gypsum_kind = REGISTRY["gypsum-logistics-by-gypsum-kind"]
gypsum_logistics_quarry_lot_costs = REGISTRY["gypsum-logistics-quarry-lot-costs"]
