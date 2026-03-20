"""Reports: zinc_concentrate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "zinc-concentrate-logistics-pipeline": (
            "consignments_by_state=count:zinc_concentrate_consignment.state",
            "zinc_concentrate_stockpile_lot_by_terminal_name="
            "count:zinc_concentrate_stockpile_lot.terminal_name",
            "zinc_concentrate_assay_certificate_by_state="
            "count:zinc_concentrate_assay_certificate.state",
        ),
        "zinc-concentrate-logistics-by-concentrate-kind": (
            "freight_cents_by_concentrate_kind="
            "totals:zinc_concentrate_consignment.concentrate_kind:freight_cents:!cancelled",
            "freight_total_cents=money:zinc_concentrate_consignment.freight_cents:freight_known",
        ),
        "zinc-concentrate-logistics-stockpile-lot-costs": (
            "loaded_zinc_concentrate_stockpile_lot_totals="
            "field_totals:zinc_concentrate_stockpile_lot(lot_cents,bag_count):loaded",
            "assay_cents_by_state=totals:zinc_concentrate_assay_certificate.state:assay_cents",
        ),
    }
)
zinc_concentrate_logistics_pipeline = REGISTRY["zinc-concentrate-logistics-pipeline"]
zinc_concentrate_logistics_by_concentrate_kind = REGISTRY[
    "zinc-concentrate-logistics-by-concentrate-kind"
]
zinc_concentrate_logistics_stockpile_lot_costs = REGISTRY[
    "zinc-concentrate-logistics-stockpile-lot-costs"
]
