"""Reports: manganese_ore_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "manganese-ore-logistics-pipeline": (
            "consignments_by_state=count:manganese_ore_consignment.state",
            "stockpile_lot_by_mine_name=count:manganese_ore_stockpile_lot.mine_name",
            "assays_by_state=count:manganese_ore_assay_certificate.state",
        ),
        "manganese-ore-logistics-by-ore-kind": (
            "freight_cents_by_ore_kind=totals:manganese_ore_consignment.ore_kind:freight_cents:!cancelled",
            "freight_total_cents=money:manganese_ore_consignment.freight_cents:freight_known",
        ),
        "manganese-ore-logistics-stockpile-lot-costs": (
            "loaded_stockpile_lot_totals=field_totals:manganese_ore_stockpile_lot(lot_cents,pile_count):loaded",
            "assay_cents_by_state=totals:manganese_ore_assay_certificate.state:assay_cents",
        ),
    }
)
manganese_ore_logistics_pipeline = REGISTRY["manganese-ore-logistics-pipeline"]
manganese_ore_logistics_by_ore_kind = REGISTRY["manganese-ore-logistics-by-ore-kind"]
manganese_ore_logistics_stockpile_lot_costs = REGISTRY[
    "manganese-ore-logistics-stockpile-lot-costs"
]
