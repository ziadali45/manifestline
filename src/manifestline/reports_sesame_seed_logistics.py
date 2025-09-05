"""Reports: sesame_seed_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sesame-seed-logistics-pipeline": (
            "consignments_by_state=count:sesame_consignment.state",
            "sesame_harvest_lot_by_farm_name=count:sesame_harvest_lot.farm_name",
            "sesame_purity_assay_by_state=count:sesame_purity_assay.state",
        ),
        "sesame-seed-logistics-by-seed-kind": (
            "freight_cents_by_seed_kind="
            "totals:sesame_consignment.seed_kind:freight_cents:!cancelled",
            "freight_total_cents=money:sesame_consignment.freight_cents:freight_known",
        ),
        "sesame-seed-logistics-harvest-lot-costs": (
            "accepted_sesame_harvest_lot_totals="
            "field_totals:sesame_harvest_lot(seed_cents,bag_count):accepted",
            "testing_cents_by_state=totals:sesame_purity_assay.state:testing_cents",
        ),
    }
)
sesame_seed_logistics_pipeline = REGISTRY["sesame-seed-logistics-pipeline"]
sesame_seed_logistics_by_seed_kind = REGISTRY["sesame-seed-logistics-by-seed-kind"]
sesame_seed_logistics_harvest_lot_costs = REGISTRY["sesame-seed-logistics-harvest-lot-costs"]
