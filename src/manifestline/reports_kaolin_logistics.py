"""Reports: kaolin_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "kaolin-logistics-pipeline": (
            "consignments_by_state=count:kaolin_consignment.state",
            "kaolin_pit_lot_by_pit_name=count:kaolin_pit_lot.pit_name",
            "kaolin_brightness_assay_by_state=count:kaolin_brightness_assay.state",
        ),
        "kaolin-logistics-by-kaolin-kind": (
            "freight_cents_by_kaolin_kind="
            "totals:kaolin_consignment.kaolin_kind:freight_cents:!cancelled",
            "freight_total_cents=money:kaolin_consignment.freight_cents:freight_known",
        ),
        "kaolin-logistics-pit-lot-costs": (
            "refined_kaolin_pit_lot_totals="
            "field_totals:kaolin_pit_lot(lot_cents,pallet_count):refined",
            "assay_cents_by_state=totals:kaolin_brightness_assay.state:assay_cents",
        ),
    }
)
kaolin_logistics_pipeline = REGISTRY["kaolin-logistics-pipeline"]
kaolin_logistics_by_kaolin_kind = REGISTRY["kaolin-logistics-by-kaolin-kind"]
kaolin_logistics_pit_lot_costs = REGISTRY["kaolin-logistics-pit-lot-costs"]
