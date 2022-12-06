"""Reports: breakbulk, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "breakbulk-pipeline",
            (
                ("bookings_by_state", "count", "breakbulk_booking", "state"),
                ("tallies_by_state", "count", "breakbulk_tally", "state"),
                ("claims_by_type", "count", "breakbulk_claim", "claim_type"),
            ),
        ),
        (
            "breakbulk-freight-by-commodity",
            (
                (
                    "freight_cents_by_commodity",
                    "totals",
                    "breakbulk_booking",
                    "commodity",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "claim_cents_by_type",
                    "totals",
                    "breakbulk_claim",
                    "claim_type",
                    "claimed_cents",
                    ("rejected",),
                ),
                ("freight_total", "money", "breakbulk_booking", "freight_cents"),
            ),
        ),
        (
            "breakbulk-handling-costs",
            (
                (
                    "lift_totals",
                    "field_totals",
                    "lift_plan",
                    ("cost_cents", "weight_grams"),
                    ("landed",),
                ),
                (
                    "dunnage_totals",
                    "field_totals",
                    "dunnage_record",
                    ("cost_cents", "quantity"),
                    ("installed", "removed"),
                ),
            ),
        ),
    )
)
