"""Reports: agri_bulk, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "agri-bulk-pipeline",
            (
                ("shipments_by_state", "count", "agri_bulk_shipment", "state"),
                ("silo_lots_by_state", "count", "grain_silo_lot", "state"),
                ("discharge_records_by_state", "count", "bulk_discharge_record", "state"),
            ),
        ),
        (
            "agri-freight-by-cargo-type",
            (
                (
                    "freight_cents_by_cargo_type",
                    "totals",
                    "agri_bulk_shipment",
                    "cargo_type",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "agri_bulk_shipment", "freight_cents"),
            ),
        ),
        (
            "agri-discharge-costs",
            (
                (
                    "closed_discharge_totals",
                    "field_totals",
                    "bulk_discharge_record",
                    ("discharge_cents", "discharged_grams"),
                    ("closed",),
                ),
                (
                    "silo_storage_cents_by_state",
                    "totals",
                    "grain_silo_lot",
                    "state",
                    "storage_cents",
                    (),
                ),
            ),
        ),
    )
)
