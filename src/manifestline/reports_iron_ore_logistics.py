"""Reports: iron_ore_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "iron-ore-logistics-pipeline": (
            "shipments_by_state=count:iron_ore_shipment.state",
            "lots_by_stockpile_name=count:iron_ore_stockpile_lot.stockpile_name",
            "assays_by_state=count:iron_ore_assay_certificate.state",
        ),
        "iron-ore-logistics-by-ore-kind": (
            "by_ore_kind=totals:iron_ore_shipment.ore_kind:freight_cents:!cancelled",
            "freight_total_cents=money:iron_ore_shipment.freight_cents:freight_known",
        ),
        "iron-ore-logistics-lot-costs": (
            "lot_totals=field_totals:iron_ore_stockpile_lot(handling_cents,wagon_count):loaded",
            "assay_cents_by_state=totals:iron_ore_assay_certificate.state:assay_cents",
        ),
    }
)
iron_ore_logistics_pipeline = REGISTRY["iron-ore-logistics-pipeline"]
iron_ore_logistics_by_ore_kind = REGISTRY["iron-ore-logistics-by-ore-kind"]
iron_ore_logistics_lot_costs = REGISTRY["iron-ore-logistics-lot-costs"]
