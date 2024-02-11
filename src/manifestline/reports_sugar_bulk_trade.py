"""Reports: sugar_bulk_trade, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    {
        "sugar-bulk-trade-pipeline": (
            "consignments_by_state=count:sugar_consignment.state",
            "sugar_polarisation_test_by_method=count:sugar_polarisation_test.method",
            "sugar_hold_inspection_by_state=count:sugar_hold_inspection.state",
        ),
        "sugar-bulk-trade-by-grade": (
            "freight_cents_by_grade=totals:sugar_consignment.grade:freight_cents:!cancelled",
            "freight_total_cents=money:sugar_consignment.freight_cents:freight_known",
        ),
        "sugar-bulk-trade-warehouse-costs": (
            (
                "stored_sugar_warehouse_receipt_totals="
                "field_totals:sugar_warehouse_receipt(storage_cents,stack_count):stored"
            ),
            "test_cents_by_state=totals:sugar_polarisation_test.state:test_cents",
        ),
    }
)
sugar_bulk_trade_pipeline = REGISTRY["sugar-bulk-trade-pipeline"]
sugar_bulk_trade_by_grade = REGISTRY["sugar-bulk-trade-by-grade"]
sugar_bulk_trade_warehouse_costs = REGISTRY["sugar-bulk-trade-warehouse-costs"]
