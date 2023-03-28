"""Reports: mining_logistics, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "mining-logistics-pipeline",
            (
                ("programmes_by_state", "count", "mining_freight_programme", "state"),
                ("ore_shipments_by_state", "count", "ore_export_shipment", "state"),
                ("concentrate_lots_by_state", "count", "concentrate_lot", "state"),
            ),
        ),
        (
            "mining-freight-by-commodity",
            (
                (
                    "contract_cents_by_commodity",
                    "totals",
                    "mining_freight_programme",
                    "commodity",
                    "contract_cents",
                    ("terminated",),
                ),
                ("contract", "money", "mining_freight_programme", "contract_cents"),
            ),
        ),
        (
            "mining-cargo-values",
            (
                (
                    "shipped_concentrate_totals",
                    "field_totals",
                    "concentrate_lot",
                    ("value_cents", "weight_grams"),
                    ("shipped",),
                ),
                (
                    "ore_freight_cents_by_state",
                    "totals",
                    "ore_export_shipment",
                    "state",
                    "freight_cents",
                    (),
                ),
            ),
        ),
    )
)
