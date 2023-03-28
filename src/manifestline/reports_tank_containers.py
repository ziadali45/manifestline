"""Reports: tank_containers, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "tank-pipeline",
            (
                ("units_by_state", "count", "tank_unit", "state"),
                ("bookings_by_state", "count", "tank_booking", "state"),
                ("cleanings_by_wash_type", "count", "tank_cleaning_record", "wash_type"),
            ),
        ),
        (
            "tank-freight-by-cargo",
            (
                (
                    "freight_cents_by_cargo",
                    "totals",
                    "tank_booking",
                    "cargo_name",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "tank_booking", "freight_cents"),
            ),
        ),
        (
            "tank-maintenance-costs",
            (
                (
                    "completed_repair_totals",
                    "field_totals",
                    "tank_repair_order",
                    ("repair_cents", "labour_minutes"),
                    ("completed",),
                ),
                (
                    "cleaning_cost_cents_by_wash_type",
                    "totals",
                    "tank_cleaning_record",
                    "wash_type",
                    "cost_cents",
                    ("failed",),
                ),
            ),
        ),
    )
)
