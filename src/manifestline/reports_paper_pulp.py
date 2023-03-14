"""Reports: paper_pulp, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "paper-pulp-pipeline",
            (
                ("shipments_by_state", "count", "pulp_shipment", "state"),
                ("reel_lots_by_state", "count", "paper_reel_lot", "state"),
                ("damage_claims_by_state", "count", "reel_damage_claim", "state"),
            ),
        ),
        (
            "pulp-freight-by-grade",
            (
                (
                    "freight_cents_by_pulp_grade",
                    "totals",
                    "pulp_shipment",
                    "pulp_grade",
                    "freight_cents",
                    ("rejected",),
                ),
                ("freight", "money", "pulp_shipment", "freight_cents"),
            ),
        ),
        (
            "paper-damage-costs",
            (
                (
                    "closed_claim_totals",
                    "field_totals",
                    "reel_damage_claim",
                    ("claim_cents", "damaged_reels"),
                    ("closed",),
                ),
                (
                    "reel_lot_value_cents_by_state",
                    "totals",
                    "paper_reel_lot",
                    "state",
                    "value_cents",
                    (),
                ),
            ),
        ),
    )
)
