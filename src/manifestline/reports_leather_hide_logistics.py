"""Reports: leather_hide_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "leather-hide-logistics-pipeline": (
            "consignments_by_state=count:leather_hide_consignment.state",
            "leather_hide_pallet_lot_by_grade_name=count:leather_hide_pallet_lot.grade_name",
            "leather_hide_grading_inspection_by_state=count:leather_hide_grading_inspection.state",
        ),
        "leather-hide-logistics-by-hide-kind": (
            (
                "freight_cents_by_hide_kind="
                "totals:leather_hide_consignment.hide_kind:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:leather_hide_consignment.freight_cents:freight_known",
        ),
        "leather-hide-logistics-pallet-lot-costs": (
            (
                "shipped_leather_hide_pallet_lot_totals="
                "field_totals:leather_hide_pallet_lot(lot_cents,hide_count):shipped"
            ),
            (
                "inspection_cents_by_state="
                "totals:leather_hide_grading_inspection.state:inspection_cents"
            ),
        ),
    }
)
leather_hide_logistics_pipeline = REGISTRY["leather-hide-logistics-pipeline"]
leather_hide_logistics_by_hide_kind = REGISTRY["leather-hide-logistics-by-hide-kind"]
leather_hide_logistics_pallet_lot_costs = REGISTRY["leather-hide-logistics-pallet-lot-costs"]
