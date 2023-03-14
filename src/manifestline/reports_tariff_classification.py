"""Reports: tariff_classification, registered into the report registry."""

from manifestline.report_specs import spec_registry

REGISTRY = spec_registry(
    (
        (
            "tariff-classification-pipeline",
            (
                ("cases_by_state", "count", "hs_classification_case", "state"),
                ("rulings_by_state", "count", "binding_tariff_ruling", "state"),
                ("appeals_by_grounds", "count", "classification_appeal", "grounds"),
            ),
        ),
        (
            "tariff-duty-assessed",
            (
                (
                    "assessed_duty_cents_by_hs_code",
                    "totals",
                    "tariff_line_assessment",
                    "hs_code",
                    "assessed_duty_cents",
                    ("disputed",),
                ),
                (
                    "relief_totals",
                    "field_totals",
                    "duty_relief_claim",
                    ("claimed_cents", "approved_cents"),
                    ("approved", "paid"),
                ),
                (
                    "case_customs_value",
                    "money",
                    "hs_classification_case",
                    "customs_value_cents",
                ),
            ),
        ),
        (
            "tariff-rulings-and-schedules",
            (
                (
                    "opinion_fees_cents_by_kind",
                    "totals",
                    "classification_opinion",
                    "opinion_kind",
                    "fee_cents",
                    ("superseded",),
                ),
                (
                    "issued_ruling_totals",
                    "field_totals",
                    "binding_tariff_ruling",
                    ("fee_cents", "covered_lines"),
                    ("issued",),
                ),
                (
                    "schedule_totals",
                    "field_totals",
                    "tariff_schedule_update",
                    ("lines_changed", "implementation_cents"),
                    ("adopted", "effective"),
                ),
            ),
        ),
    )
)
