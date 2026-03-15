"""Reports: perlite_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "perlite-logistics-pipeline": (
            "consignments_by_state=count:perlite_consignment.state",
            "perlite_ore_lot_by_mine_name=count:perlite_ore_lot.mine_name",
            "perlite_density_assay_by_state=count:perlite_density_assay.state",
        ),
        "perlite-logistics-by-perlite-kind": (
            "freight_cents_by_perlite_kind="
            "totals:perlite_consignment.perlite_kind:freight_cents:!cancelled",
            "freight_total_cents=money:perlite_consignment.freight_cents:freight_known",
        ),
        "perlite-logistics-ore-lot-costs": (
            "expanded_perlite_ore_lot_totals="
            "field_totals:perlite_ore_lot(lot_cents,bulk_bag_count):expanded",
            "assay_cents_by_state=totals:perlite_density_assay.state:assay_cents",
        ),
    }
)
perlite_logistics_pipeline = REGISTRY["perlite-logistics-pipeline"]
perlite_logistics_by_perlite_kind = REGISTRY["perlite-logistics-by-perlite-kind"]
perlite_logistics_ore_lot_costs = REGISTRY["perlite-logistics-ore-lot-costs"]
