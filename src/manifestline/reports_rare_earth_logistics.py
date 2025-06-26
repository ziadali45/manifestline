"""Reports: rare_earth_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "rare-earth-logistics-pipeline": (
            "consignments_by_state=count:rare_earth_consignment.state",
            "rare_earth_oxide_lot_by_refinery_name=count:rare_earth_oxide_lot.refinery_name",
            "rare_earth_purity_assay_by_state=count:rare_earth_purity_assay.state",
        ),
        "rare-earth-logistics-by-oxide-kind": (
            (
                "freight_cents_by_oxide_kind="
                "totals:rare_earth_consignment.oxide_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:rare_earth_consignment.freight_cents:freight_known",
        ),
        "rare-earth-logistics-rare-earth-oxide-lot-costs": (
            (
                "shipped_rare_earth_oxide_lot_totals="
                "field_totals:rare_earth_oxide_lot(lot_cents,drum_count):shipped"
            ),
            "test_cents_by_state=totals:rare_earth_purity_assay.state:test_cents",
        ),
    }
)
rare_earth_logistics_pipeline = REGISTRY["rare-earth-logistics-pipeline"]
rare_earth_logistics_by_oxide_kind = REGISTRY["rare-earth-logistics-by-oxide-kind"]
rare_earth_logistics_rare_earth_oxide_lot_costs = REGISTRY[
    "rare-earth-logistics-rare-earth-oxide-lot-costs"
]
