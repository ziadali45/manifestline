"""Reports: silica_sand_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "silica-sand-logistics-pipeline": (
            "consignments_by_state=count:silica_sand_consignment.state",
            "silica_sand_pit_lot_by_pit_name=count:silica_sand_pit_lot.pit_name",
            "silica_sand_purity_assay_by_state=count:silica_sand_purity_assay.state",
        ),
        "silica-sand-logistics-by-sand-kind": (
            "freight_cents_by_sand_kind="
            "totals:silica_sand_consignment.sand_kind:freight_cents:!cancelled",
            "freight_total_cents=money:silica_sand_consignment.freight_cents:freight_known",
        ),
        "silica-sand-logistics-pit-lot-costs": (
            "dried_silica_sand_pit_lot_totals="
            "field_totals:silica_sand_pit_lot(lot_cents,bulk_bag_count):dried",
            "assay_cents_by_state=totals:silica_sand_purity_assay.state:assay_cents",
        ),
    }
)
silica_sand_logistics_pipeline = REGISTRY["silica-sand-logistics-pipeline"]
silica_sand_logistics_by_sand_kind = REGISTRY["silica-sand-logistics-by-sand-kind"]
silica_sand_logistics_pit_lot_costs = REGISTRY["silica-sand-logistics-pit-lot-costs"]
