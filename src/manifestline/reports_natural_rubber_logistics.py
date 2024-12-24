"""Reports: natural_rubber_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "natural-rubber-logistics-pipeline": (
            "consignments_by_state=count:natural_rubber_consignment.state",
            "natural_rubber_bale_lot_by_wrap_kind=count:natural_rubber_bale_lot.wrap_kind",
            (
                "natural_rubber_dirt_content_test_by_state="
                "count:natural_rubber_dirt_content_test.state"
            ),
        ),
        "natural-rubber-logistics-by-rubber-grade": (
            (
                "freight_cents_by_rubber_grade="
                "totals:natural_rubber_consignment.rubber_grade:freight_cents:!cancelled"
            ),
            "freight_total_cents=money:natural_rubber_consignment.freight_cents:freight_known",
        ),
        "natural-rubber-logistics-bale-lot-costs": (
            (
                "shipped_natural_rubber_bale_lot_totals="
                "field_totals:natural_rubber_bale_lot(lot_cents,bale_count):shipped"
            ),
            "test_cents_by_state=totals:natural_rubber_dirt_content_test.state:test_cents",
        ),
    }
)
natural_rubber_logistics_pipeline = REGISTRY["natural-rubber-logistics-pipeline"]
natural_rubber_logistics_by_rubber_grade = REGISTRY["natural-rubber-logistics-by-rubber-grade"]
natural_rubber_logistics_bale_lot_costs = REGISTRY["natural-rubber-logistics-bale-lot-costs"]
