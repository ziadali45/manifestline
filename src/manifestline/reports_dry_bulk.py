"""Reports: dry_bulk, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "dry-bulk-pipeline",
            (
                ("voyages_by_state", "count", "dry_bulk_voyage", "state"),
                ("cargo_lots_by_state", "count", "dry_bulk_cargo_lot", "state"),
                ("hold_inspections_by_state", "count", "dry_bulk_hold_inspection", "state"),
            ),
        ),
        (
            "dry-bulk-freight-by-cargo",
            (
                (
                    "freight_cents_by_cargo_type",
                    "totals",
                    "dry_bulk_voyage",
                    "cargo_type",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "dry_bulk_voyage", "freight_cents"),
            ),
        ),
        (
            "dry-bulk-discharge-and-lots",
            (
                (
                    "completed_discharge_totals",
                    "field_totals",
                    "dry_bulk_discharge_record",
                    ("discharged_grams", "cost_cents"),
                    ("completed",),
                ),
                (
                    "lot_value_cents_by_state",
                    "totals",
                    "dry_bulk_cargo_lot",
                    "state",
                    "value_cents",
                    (),
                ),
            ),
        ),
    )
)
