"""Reports: household_goods, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "household-goods-pipeline",
            (
                ("moves_by_state", "count", "household_move", "state"),
                ("surveys_by_state", "count", "household_survey", "state"),
                ("inventory_items_by_state", "count", "household_inventory_item", "state"),
            ),
        ),
        (
            "household-freight-by-service",
            (
                (
                    "freight_cents_by_service_level",
                    "totals",
                    "household_move",
                    "service_level",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "household_move", "freight_cents"),
            ),
        ),
        (
            "household-storage-and-value",
            (
                (
                    "delivered_item_totals",
                    "field_totals",
                    "household_inventory_item",
                    ("declared_value_cents", "quantity"),
                    ("delivered",),
                ),
                (
                    "storage_rate_cents_by_state",
                    "totals",
                    "household_storage_booking",
                    "state",
                    "monthly_rate_cents",
                    (),
                ),
            ),
        ),
    )
)
