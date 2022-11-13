"""Reports: cross_trade, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "cross-trade-pipeline",
            (
                ("bookings_by_state", "count", "cross_trade_booking", "state"),
                ("switch_requests_by_state", "count", "switch_bill_request", "state"),
                ("settlements_by_state", "count", "cross_trade_settlement", "state"),
            ),
        ),
        (
            "cross-trade-freight-by-origin",
            (
                (
                    "freight_cents_by_origin",
                    "totals",
                    "cross_trade_booking",
                    "origin_country",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "settlement_cents_by_currency",
                    "totals",
                    "cross_trade_settlement",
                    "settlement_currency",
                    "amount_cents",
                    ("written_off",),
                ),
                ("freight_total", "money", "cross_trade_booking", "freight_cents"),
            ),
        ),
        (
            "cross-trade-handling-costs",
            (
                (
                    "switch_fee_totals",
                    "field_totals",
                    "switch_bill_request",
                    ("fee_cents",),
                    ("issued",),
                ),
                (
                    "inspection_totals",
                    "field_totals",
                    "third_country_inspection",
                    ("fee_cents", "defect_count"),
                    ("passed",),
                ),
            ),
        ),
    )
)
