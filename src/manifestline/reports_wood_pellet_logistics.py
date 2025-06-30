"""Reports: wood_pellet_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "wood-pellet-logistics-pipeline": (
            "shipments_by_state=count:wood_pellet_shipment.state",
            "lots_by_mill_name=count:wood_pellet_production_lot.mill_name",
            "assays_by_state=count:wood_pellet_quality_certificate.state",
        ),
        "wood-pellet-logistics-by-pellet-kind": (
            "by_pellet_kind=totals:wood_pellet_shipment.pellet_kind:freight_cents:!cancelled",
            "freight_total_cents=money:wood_pellet_shipment.freight_cents:freight_known",
        ),
        "wood-pellet-logistics-lot-costs": (
            "lot_totals=field_totals:wood_pellet_production_lot(production_cents,bag_count):bagged",
            "assay_cents_by_state=totals:wood_pellet_quality_certificate.state:test_cents",
        ),
    }
)
wood_pellet_logistics_pipeline = REGISTRY["wood-pellet-logistics-pipeline"]
wood_pellet_logistics_by_pellet_kind = REGISTRY["wood-pellet-logistics-by-pellet-kind"]
wood_pellet_logistics_lot_costs = REGISTRY["wood-pellet-logistics-lot-costs"]
