"""Reports: air_cargo, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "air-waybill-pipeline",
            (
                ("by_state", "count", "air_waybill", "state"),
                ("by_origin", "count", "air_waybill", "origin_airport"),
                ("screening_by_state", "count", "air_screening", "state"),
            ),
        ),
        (
            "air-freight-revenue",
            (
                (
                    "freight_cents_by_origin",
                    "totals",
                    "air_waybill",
                    "origin_airport",
                    "freight_cents",
                    ("cancelled",),
                ),
                ("freight_total_cents", "money", "air_waybill", "freight_cents", "freight_known"),
            ),
        ),
        (
            "air-screening-posture",
            (
                ("by_method", "count", "air_screening", "method"),
                (
                    "cleared_totals",
                    "field_totals",
                    "air_screening",
                    ("fee_cents", "pieces_screened"),
                    ("cleared",),
                ),
                (
                    "claims_cents_by_type",
                    "totals",
                    "airline_claim",
                    "claim_type",
                    "claimed_cents",
                    (),
                ),
            ),
        ),
    )
)
air_waybill_pipeline = REGISTRY["air-waybill-pipeline"]
air_freight_revenue = REGISTRY["air-freight-revenue"]
air_screening_posture = REGISTRY["air-screening-posture"]
