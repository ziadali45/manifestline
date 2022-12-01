"""Reports: valuables, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "valuables-pipeline",
            (
                ("shipments_by_state", "count", "valuable_shipment", "state"),
                ("parcels_by_state", "count", "valuable_parcel", "state"),
                ("seal_checks_by_state", "count", "valuable_seal_check", "state"),
            ),
        ),
        (
            "valuables-freight-by-commodity",
            (
                (
                    "freight_cents_by_commodity",
                    "totals",
                    "valuable_shipment",
                    "commodity",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "valuable_shipment", "freight_cents"),
            ),
        ),
        (
            "valuables-parcel-and-vault",
            (
                (
                    "delivered_parcel_totals",
                    "field_totals",
                    "valuable_parcel",
                    ("declared_value_cents", "weight_grams"),
                    ("delivered",),
                ),
                (
                    "deposit_value_cents_by_state",
                    "totals",
                    "vault_deposit_record",
                    "state",
                    "deposit_value_cents",
                    (),
                ),
            ),
        ),
    )
)
