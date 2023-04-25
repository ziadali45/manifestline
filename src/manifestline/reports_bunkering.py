"""Reports: bunkering, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "bunkering-pipeline",
            (
                ("deliveries_by_state", "count", "bunker_delivery", "state"),
                ("deliveries_by_fuel_grade", "count", "bunker_delivery", "fuel_grade"),
                ("quality_claims_by_type", "count", "fuel_quality_claim", "claim_type"),
            ),
        ),
        (
            "bunkering-spend-by-fuel-grade",
            (
                (
                    "spend_cents_by_fuel_grade",
                    "totals",
                    "bunker_delivery",
                    "fuel_grade",
                    "total_cents",
                    ("cancelled",),
                ),
                (
                    "spend_total_cents",
                    "money",
                    "bunker_delivery",
                    "total_cents",
                    "spend_known",
                ),
            ),
        ),
        (
            "bunkering-survey-costs",
            (
                (
                    "closed_survey_totals",
                    "field_totals",
                    "bunker_quantity_survey",
                    ("fee_cents", "variance_tonnes"),
                    ("closed",),
                ),
                (
                    "quality_claim_cents_by_state",
                    "totals",
                    "fuel_quality_claim",
                    "state",
                    "claimed_cents",
                    (),
                ),
            ),
        ),
    )
)
bunkering_pipeline = REGISTRY["bunkering-pipeline"]
bunkering_spend_by_fuel_grade = REGISTRY["bunkering-spend-by-fuel-grade"]
bunkering_survey_costs = REGISTRY["bunkering-survey-costs"]
