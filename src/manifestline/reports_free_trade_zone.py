"""Reports: free_trade_zone, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "free-trade-zone-pipeline",
            (
                ("admissions_by_state", "count", "ftz_admission", "state"),
                (
                    "permits_by_operation",
                    "count",
                    "ftz_manipulation_permit",
                    "operation",
                ),
                ("counts_by_state", "count", "ftz_inventory_count", "state"),
            ),
        ),
        (
            "free-trade-zone-value-by-zone",
            (
                (
                    "customs_value_cents_by_zone",
                    "totals",
                    "ftz_admission",
                    "zone_name",
                    "customs_value_cents",
                    ("cancelled",),
                ),
                (
                    "customs_value_total_cents",
                    "money",
                    "ftz_admission",
                    "customs_value_cents",
                    "customs_value_known",
                ),
            ),
        ),
        (
            "free-trade-zone-operation-costs",
            (
                (
                    "completed_permit_totals",
                    "field_totals",
                    "ftz_manipulation_permit",
                    ("permit_cents", "worker_count"),
                    ("completed",),
                ),
                (
                    "count_fee_cents_by_state",
                    "totals",
                    "ftz_inventory_count",
                    "state",
                    "count_fee_cents",
                    (),
                ),
            ),
        ),
    )
)
free_trade_zone_pipeline = REGISTRY["free-trade-zone-pipeline"]
free_trade_zone_value_by_zone = REGISTRY["free-trade-zone-value-by-zone"]
free_trade_zone_operation_costs = REGISTRY["free-trade-zone-operation-costs"]
