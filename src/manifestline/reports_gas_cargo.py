"""Reports: gas_cargo, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "gas-cargo-pipeline",
            (
                ("shipments_by_state", "count", "gas_cargo_shipment", "state"),
                ("cylinder_batches_by_state", "count", "gas_cylinder_batch", "state"),
                ("boil_off_records_by_state", "count", "boil_off_record", "state"),
            ),
        ),
        (
            "gas-freight-by-cargo-form",
            (
                (
                    "freight_cents_by_cargo_form",
                    "totals",
                    "gas_cargo_shipment",
                    "cargo_form",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "gas_cargo_shipment", "freight_cents"),
            ),
        ),
        (
            "gas-boil-off-costs",
            (
                (
                    "closed_boil_off_totals",
                    "field_totals",
                    "boil_off_record",
                    ("cargo_value_cents", "loss_grams"),
                    ("closed",),
                ),
                (
                    "cylinder_batch_value_cents_by_state",
                    "totals",
                    "gas_cylinder_batch",
                    "state",
                    "value_cents",
                    (),
                ),
            ),
        ),
    )
)
