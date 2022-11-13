"""Reports: origin_certification, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "origin-certification-pipeline",
            (
                ("applications_by_state", "count", "origin_certificate_application", "state"),
                ("issuances_by_state", "count", "origin_certificate_issuance", "state"),
                ("audits_by_kind", "count", "origin_audit_case", "audit_kind"),
            ),
        ),
        (
            "origin-preference-value",
            (
                (
                    "claims_by_criterion",
                    "count",
                    "preferential_origin_claim",
                    "origin_criterion",
                ),
                (
                    "duty_saved_cents_by_agreement",
                    "totals",
                    "preferential_origin_claim",
                    "agreement_code",
                    "duty_saved_cents",
                    ("rejected",),
                ),
                (
                    "assessment_totals",
                    "field_totals",
                    "rules_of_origin_assessment",
                    ("ex_works_price_cents", "non_originating_cents"),
                    ("reviewed", "accepted"),
                ),
            ),
        ),
        (
            "origin-verification-costs",
            (
                (
                    "visit_travel_cents_by_factory",
                    "totals",
                    "origin_verification_visit",
                    "factory_name",
                    "travel_cents",
                    ("cancelled",),
                ),
                (
                    "reissued_amendment_totals",
                    "field_totals",
                    "origin_certificate_amendment",
                    ("amendment_fee_cents", "copies_reissued"),
                    ("reissued",),
                ),
                ("audit_exposure", "money", "origin_audit_case", "exposure_cents"),
            ),
        ),
    )
)
