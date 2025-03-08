"""Reports: phosphate_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "phosphate-logistics-pipeline": (
            "consignments_by_state=count:phosphate_consignment.state",
            "phosphate_rock_lot_by_mine_name=count:phosphate_rock_lot.mine_name",
            "phosphate_p2o5_assay_by_state=count:phosphate_p2o5_assay.state",
        ),
        "phosphate-logistics-by-phosphate-kind": (
            (
                "freight_cents_by_phosphate_kind="
                "totals:phosphate_consignment.phosphate_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:phosphate_consignment.freight_cents:freight_known",
        ),
        "phosphate-logistics-phosphate-rock-lot-costs": (
            (
                "shipped_phosphate_rock_lot_totals="
                "field_totals:phosphate_rock_lot(lot_cents,parcel_count):shipped"
            ),
            "test_cents_by_state=totals:phosphate_p2o5_assay.state:test_cents",
        ),
    }
)
phosphate_logistics_pipeline = REGISTRY["phosphate-logistics-pipeline"]
phosphate_logistics_by_phosphate_kind = REGISTRY["phosphate-logistics-by-phosphate-kind"]
phosphate_logistics_phosphate_rock_lot_costs = REGISTRY[
    "phosphate-logistics-phosphate-rock-lot-costs"
]
