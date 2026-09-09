"""Reports: bauxite_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "bauxite-logistics-pipeline": (
            "consignments_by_state=count:bauxite_consignment.state",
            "bauxite_mine_lot_by_pit_name=count:bauxite_mine_lot.pit_name",
            "bauxite_alumina_assay_by_state=count:bauxite_alumina_assay.state",
        ),
        "bauxite-logistics-by-ore-kind": (
            "freight_cents_by_ore_kind="
            "totals:bauxite_consignment.ore_kind:freight_cents:!cancelled",
            "freight_total_cents=money:bauxite_consignment.freight_cents:freight_known",
        ),
        "bauxite-logistics-mine-lot-costs": (
            "accepted_bauxite_mine_lot_totals="
            "field_totals:bauxite_mine_lot(ore_cents,barge_count):accepted",
            "assay_cents_by_state=totals:bauxite_alumina_assay.state:assay_cents",
        ),
    }
)
bauxite_logistics_pipeline = REGISTRY["bauxite-logistics-pipeline"]
bauxite_logistics_by_ore_kind = REGISTRY["bauxite-logistics-by-ore-kind"]
bauxite_logistics_mine_lot_costs = REGISTRY["bauxite-logistics-mine-lot-costs"]
