"""Reports: intermodal, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "intermodal-pipeline",
            (
                ("journeys_by_state", "count", "intermodal_journey", "state"),
                ("transfers_by_from_mode", "count", "mode_transfer_event", "from_mode"),
                ("delay_claims_by_mode", "count", "modal_delay_claim", "responsible_mode"),
            ),
        ),
        (
            "intermodal-freight-by-mode-sequence",
            (
                (
                    "freight_cents_by_mode_sequence",
                    "totals",
                    "intermodal_journey",
                    "mode_sequence",
                    "freight_cents",
                    ("cancelled",),
                ),
                (
                    "freight_total_cents",
                    "money",
                    "intermodal_journey",
                    "freight_cents",
                    "freight_known",
                ),
            ),
        ),
        (
            "intermodal-transfer-costs",
            (
                (
                    "transferred_lift_totals",
                    "field_totals",
                    "mode_transfer_event",
                    ("lift_cents", "handling_minutes"),
                    ("transferred",),
                ),
                (
                    "delay_claim_cents_by_state",
                    "totals",
                    "modal_delay_claim",
                    "state",
                    "claimed_cents",
                    (),
                ),
            ),
        ),
    )
)
intermodal_pipeline = REGISTRY["intermodal-pipeline"]
intermodal_freight_by_mode_sequence = REGISTRY["intermodal-freight-by-mode-sequence"]
intermodal_transfer_costs = REGISTRY["intermodal-transfer-costs"]
