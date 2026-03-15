"""Reports: bentonite_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "bentonite-logistics-pipeline": (
            "consignments_by_state=count:bentonite_consignment.state",
            "bentonite_pit_lot_by_pit_name=count:bentonite_pit_lot.pit_name",
            "bentonite_swelling_assay_by_state=count:bentonite_swelling_assay.state",
        ),
        "bentonite-logistics-by-bentonite-kind": (
            "freight_cents_by_bentonite_kind="
            "totals:bentonite_consignment.bentonite_kind:freight_cents:!cancelled",
            "freight_total_cents=money:bentonite_consignment.freight_cents:freight_known",
        ),
        "bentonite-logistics-pit-lot-costs": (
            "activated_bentonite_pit_lot_totals="
            "field_totals:bentonite_pit_lot(lot_cents,bulk_bag_count):activated",
            "assay_cents_by_state=totals:bentonite_swelling_assay.state:assay_cents",
        ),
    }
)
bentonite_logistics_pipeline = REGISTRY["bentonite-logistics-pipeline"]
bentonite_logistics_by_bentonite_kind = REGISTRY["bentonite-logistics-by-bentonite-kind"]
bentonite_logistics_pit_lot_costs = REGISTRY["bentonite-logistics-pit-lot-costs"]
