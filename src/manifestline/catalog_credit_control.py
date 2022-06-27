"""Catalogue declarations: credit_control."""

from manifestline.declarations import declare

CREDIT_LIMIT_REVIEW = declare(
    "credit_control",
    "credit_limit_review",
    "requested,analysed,approved,rejected,applied",
    "reference:text:r client_account:ref:client_account "
    "current_limit_cents:cents:r proposed_limit_cents:cents:r "
    "utilisation_bp:bp requested_on:date",
    transitions=(
        ("requested", "analysed"),
        ("requested", "rejected"),
        ("analysed", "approved"),
        ("analysed", "rejected"),
        ("approved", "applied"),
    ),
)
DUNNING_LETTER = declare(
    "credit_control",
    "dunning_letter",
    "drafted,sent,responded,escalated,closed",
    "reference:text:r client_account:ref:client_account invoice:ref:invoice "
    "stage:enum:reminder|first_notice|final_notice|legal_warning:r "
    "amount_cents:cents:r sent_on:date due_on:date",
    transitions=(
        ("drafted", "sent"),
        ("drafted", "closed"),
        ("sent", "responded"),
        ("sent", "escalated"),
        ("responded", "closed"),
        ("escalated", "closed"),
    ),
)
PAYMENT_PROMISE = declare(
    "credit_control",
    "payment_promise",
    "promised,kept,broken,renegotiated,cancelled",
    "reference:text:r client_account:ref:client_account invoice:ref:invoice "
    "promised_cents:cents:r promised_on:date:r contact_name:text "
    "instalments_count:count",
    transitions=(
        ("promised", "kept"),
        ("promised", "broken"),
        ("promised", "renegotiated"),
        ("promised", "cancelled"),
        ("renegotiated", "kept"),
        ("renegotiated", "broken"),
    ),
)
CREDIT_HOLD = declare(
    "credit_control",
    "credit_hold",
    "placed,under_review,released,escalated",
    "reference:text:r client_account:ref:client_account "
    "reason:enum:overdue_balance|limit_exceeded|dispute|insolvency_risk:r "
    "held_cents:cents:r placed_on:date review_on:date",
    transitions=(
        ("placed", "under_review"),
        ("placed", "released"),
        ("under_review", "released"),
        ("under_review", "escalated"),
        ("escalated", "released"),
    ),
)
COLLECTION_CASE = declare(
    "credit_control",
    "collection_case",
    "opened,negotiating,legal_action,settled,written_off",
    "reference:text:r client_account:ref:client_account invoice:ref:invoice "
    "claim_cents:cents:r recovered_cents:cents agency_name:text opened_on:date",
    transitions=(
        ("opened", "negotiating"),
        ("opened", "legal_action"),
        ("negotiating", "settled"),
        ("negotiating", "legal_action"),
        ("negotiating", "written_off"),
        ("legal_action", "settled"),
        ("legal_action", "written_off"),
    ),
)
BAD_DEBT_PROVISION = declare(
    "credit_control",
    "bad_debt_provision",
    "proposed,approved,posted,released,reversed",
    "reference:text:r client_account:ref:client_account provision_bp:bp:r "
    "amount_cents:cents:r period_label:text:r proposed_on:date",
    transitions=(
        ("proposed", "approved"),
        ("approved", "posted"),
        ("posted", "released"),
        ("posted", "reversed"),
    ),
)
CREDIT_INSURANCE_LIMIT = declare(
    "credit_control",
    "credit_insurance_limit",
    "applied,approved,declined,active,expired",
    "code:text:r client_account:ref:client_account insurer_name:text:r "
    "insured_limit_cents:cents:r premium_cents:cents cover_bp:bp valid_until:date",
    transitions=(
        ("applied", "approved"),
        ("applied", "declined"),
        ("approved", "active"),
        ("approved", "expired"),
        ("active", "expired"),
    ),
)
PAYMENT_BEHAVIOUR = declare(
    "credit_control",
    "payment_behaviour",
    "observed,scored,watchlisted,improved,closed",
    "code:text:r client_account:ref:client_account period_label:text:r "
    "invoices_count:count:r paid_on_time_count:count average_days_late:count "
    "on_time_bp:bp",
    transitions=(
        ("observed", "scored"),
        ("scored", "watchlisted"),
        ("scored", "improved"),
        ("watchlisted", "improved"),
        ("watchlisted", "closed"),
        ("improved", "closed"),
    ),
)

ENTITIES = (
    CREDIT_LIMIT_REVIEW,
    DUNNING_LETTER,
    PAYMENT_PROMISE,
    CREDIT_HOLD,
    COLLECTION_CASE,
    BAD_DEBT_PROVISION,
    CREDIT_INSURANCE_LIMIT,
    PAYMENT_BEHAVIOUR,
)
