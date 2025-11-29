"""Reports: feldspar_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "feldspar-logistics-pipeline": (
            "consignments_by_state=count:feldspar_consignment.state",
            "feldspar_ore_lot_by_mine_name=count:feldspar_ore_lot.mine_name",
            "feldspar_alkali_assay_by_state=count:feldspar_alkali_assay.state",
        ),
        "feldspar-logistics-by-feldspar-kind": (
            "freight_cents_by_feldspar_kind="
            "totals:feldspar_consignment.feldspar_kind:freight_cents:!cancelled",
            "freight_total_cents=money:feldspar_consignment.freight_cents:freight_known",
        ),
        "feldspar-logistics-ore-lot-costs": (
            "milled_feldspar_ore_lot_totals="
            "field_totals:feldspar_ore_lot(lot_cents,bulk_bag_count):milled",
            "assay_cents_by_state=totals:feldspar_alkali_assay.state:assay_cents",
        ),
    }
)
feldspar_logistics_pipeline = REGISTRY["feldspar-logistics-pipeline"]
feldspar_logistics_by_feldspar_kind = REGISTRY["feldspar-logistics-by-feldspar-kind"]
feldspar_logistics_ore_lot_costs = REGISTRY["feldspar-logistics-ore-lot-costs"]
