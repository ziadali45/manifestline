"""Reports: tin_concentrate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "tin-concentrate-logistics-pipeline": (
            "consignments_by_state=count:tin_concentrate_consignment.state",
            "tin_concentrate_drum_lot_by_mine_name=count:tin_concentrate_drum_lot.mine_name",
            "tin_concentrate_assay_certificate_by_state="
            "count:tin_concentrate_assay_certificate.state",
        ),
        "tin-concentrate-logistics-by-concentrate-kind": (
            "freight_cents_by_concentrate_kind="
            "totals:tin_concentrate_consignment.concentrate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:tin_concentrate_consignment.freight_cents:freight_known",
        ),
        "tin-concentrate-logistics-drum-lot-costs": (
            "loaded_tin_concentrate_drum_lot_totals="
            "field_totals:tin_concentrate_drum_lot(lot_cents,drum_count):loaded",
            "assay_cents_by_state=totals:tin_concentrate_assay_certificate.state:assay_cents",
        ),
    }
)
tin_concentrate_logistics_pipeline = REGISTRY["tin-concentrate-logistics-pipeline"]
tin_concentrate_logistics_by_concentrate_kind = REGISTRY[
    "tin-concentrate-logistics-by-concentrate-kind"
]
tin_concentrate_logistics_drum_lot_costs = REGISTRY["tin-concentrate-logistics-drum-lot-costs"]
