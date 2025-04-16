"""Reports: copper_concentrate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "copper-concentrate-logistics-pipeline": (
            "consignments_by_state=count:copper_concentrate_consignment.state",
            "stockpile_lot_by_terminal_name=count:copper_concentrate_stockpile_lot.terminal_name",
            "assays_by_state=count:copper_concentrate_assay_certificate.state",
        ),
        "copper-concentrate-logistics-by-concentrate-kind": (
            "freight_cents_by_concentrate_kind=totals:copper_concentrate_consignment.concentrate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:copper_concentrate_consignment.freight_cents:freight_known",
        ),
        "copper-concentrate-logistics-stockpile-lot-costs": (
            "loaded_stockpile_lot_totals=field_totals:copper_concentrate_stockpile_lot(lot_cents,pile_count):loaded",
            "assay_cents_by_state=totals:copper_concentrate_assay_certificate.state:assay_cents",
        ),
    }
)
copper_concentrate_logistics_pipeline = REGISTRY["copper-concentrate-logistics-pipeline"]
copper_concentrate_logistics_by_concentrate_kind = REGISTRY[
    "copper-concentrate-logistics-by-concentrate-kind"
]
copper_concentrate_logistics_stockpile_lot_costs = REGISTRY[
    "copper-concentrate-logistics-stockpile-lot-costs"
]
