"""Reports: coffee_cocoa, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "coffee-cocoa-pipeline",
            (
                ("shipments_by_state", "count", "coffee_cocoa_shipment", "state"),
                ("cupping_sessions_by_state", "count", "coffee_cupping_session", "state"),
                ("quality_claims_by_state", "count", "cocoa_quality_claim", "state"),
            ),
        ),
        (
            "coffee-freight-by-commodity",
            (
                (
                    "freight_cents_by_commodity",
                    "totals",
                    "coffee_cocoa_shipment",
                    "commodity",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "coffee_cocoa_shipment", "freight_cents"),
            ),
        ),
        (
            "coffee-quality-costs",
            (
                (
                    "scored_cupping_totals",
                    "field_totals",
                    "coffee_cupping_session",
                    ("score_bp", "fee_cents"),
                    ("scored",),
                ),
                (
                    "claim_cents_by_state",
                    "totals",
                    "cocoa_quality_claim",
                    "state",
                    "claim_cents",
                    (),
                ),
            ),
        ),
    )
)
