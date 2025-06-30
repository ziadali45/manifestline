"""Reports: pistachio_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "pistachio-logistics-pipeline": (
            "consignments_by_state=count:pistachio_consignment.state",
            "pistachio_harvest_lot_by_orchard_name=count:pistachio_harvest_lot.orchard_name",
            "pistachio_aflatoxin_assay_by_state=count:pistachio_aflatoxin_assay.state",
        ),
        "pistachio-logistics-by-variety-kind": (
            "freight_cents_by_variety_kind="
            "totals:pistachio_consignment.variety_kind:freight_cents:!cancelled",
            "freight_total_cents=money:pistachio_consignment.freight_cents:freight_known",
        ),
        "pistachio-logistics-harvest-lot-costs": (
            "sorted_pistachio_harvest_lot_totals="
            "field_totals:pistachio_harvest_lot(lot_cents,bin_count):sorted",
            "assay_cents_by_state=totals:pistachio_aflatoxin_assay.state:assay_cents",
        ),
    }
)
pistachio_logistics_pipeline = REGISTRY["pistachio-logistics-pipeline"]
pistachio_logistics_by_variety_kind = REGISTRY["pistachio-logistics-by-variety-kind"]
pistachio_logistics_harvest_lot_costs = REGISTRY["pistachio-logistics-harvest-lot-costs"]
