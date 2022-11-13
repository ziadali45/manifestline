"""Reports: bonded_operations, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "bonded-pipeline",
            (
                ("warehouses_by_state", "count", "bonded_warehouse", "state"),
                ("lots_by_state", "count", "bonded_stock_lot", "state"),
                ("release_orders_by_state", "count", "bonded_release_order", "state"),
            ),
        ),
        (
            "bonded-duty-by-commodity",
            (
                (
                    "duty_suspended_cents_by_commodity",
                    "totals",
                    "bonded_stock_lot",
                    "commodity",
                    "duty_suspended_cents",
                    ("released", "seized"),
                ),
                (
                    "guarantee_cents_by_guarantor",
                    "totals",
                    "bond_guarantee_record",
                    "guarantor",
                    "guarantee_cents",
                    ("expired", "released"),
                ),
                ("duty_suspended_total", "money", "bonded_stock_lot", "duty_suspended_cents"),
            ),
        ),
        (
            "bonded-release-totals",
            (
                (
                    "release_totals",
                    "field_totals",
                    "bonded_release_order",
                    ("duty_paid_cents", "release_quantity"),
                    ("released",),
                ),
                (
                    "audit_totals",
                    "field_totals",
                    "bonded_compliance_audit",
                    ("penalty_cents", "finding_count"),
                    ("closed",),
                ),
            ),
        ),
    )
)
