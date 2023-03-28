"""Reports: wine_spirits, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "wine-spirits-pipeline",
            (
                ("shipments_by_state", "count", "wine_shipment", "state"),
                ("excise_records_by_state", "count", "spirits_excise_record", "state"),
                ("breakage_claims_by_state", "count", "bottle_breakage_claim", "state"),
            ),
        ),
        (
            "wine-freight-by-beverage-type",
            (
                (
                    "freight_cents_by_beverage_type",
                    "totals",
                    "wine_shipment",
                    "beverage_type",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight", "money", "wine_shipment", "freight_cents"),
            ),
        ),
        (
            "wine-breakage-costs",
            (
                (
                    "settled_breakage_totals",
                    "field_totals",
                    "bottle_breakage_claim",
                    ("claim_cents", "broken_count"),
                    ("settled",),
                ),
                (
                    "case_lot_value_cents_by_state",
                    "totals",
                    "wine_case_lot",
                    "state",
                    "value_cents",
                    (),
                ),
            ),
        ),
    )
)
