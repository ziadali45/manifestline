"""Catalogue declarations: freight audit."""

from manifestline.declarations import declare

AUDIT_CASE = declare(
    "freight_audit",
    "audit_case",
    "opened,in_review,findings_issued,closed,abandoned",
    "reference:text:r client_account:ref:client_account carrier:ref:carrier "
    "scope:enum:ocean|air|road|parcel:r period_start:date:r period_end:date "
    "invoices_in_scope:count potential_saving_cents:cents auditor:text",
    transitions=(
        ("opened", "in_review"),
        ("opened", "abandoned"),
        ("in_review", "findings_issued"),
        ("in_review", "abandoned"),
        ("findings_issued", "closed"),
    ),
)
RATE_DISCREPANCY = declare(
    "freight_audit",
    "rate_discrepancy",
    "detected,confirmed,disputed,resolved,written_off",
    "reference:text:r audit_case:ref:audit_case:r invoice:ref:invoice "
    "charge_kind:enum:ocean_freight|bunker|terminal|documentation|demurrage:r "
    "billed_cents:cents:r contracted_cents:cents:r variance_bp:bp "
    "detected_on:date",
    transitions=(
        ("detected", "confirmed"),
        ("detected", "written_off"),
        ("confirmed", "disputed"),
        ("confirmed", "resolved"),
        ("disputed", "resolved"),
        ("disputed", "written_off"),
    ),
)
OVERCHARGE_CLAIM = declare(
    "freight_audit",
    "overcharge_claim",
    "drafted,filed,acknowledged,settled,rejected",
    "reference:text:r rate_discrepancy:ref:rate_discrepancy:r "
    "carrier:ref:carrier claimed_cents:cents:r filed_on:date "
    "response_due_on:date "
    "claim_basis:enum:contract_rate|tariff|duplicate_billing|wrong_currency:r",
    transitions=(
        ("drafted", "filed"),
        ("filed", "acknowledged"),
        ("filed", "rejected"),
        ("acknowledged", "settled"),
        ("acknowledged", "rejected"),
    ),
)
AUDIT_SAVING = declare(
    "freight_audit",
    "audit_saving",
    "identified,verified,realised,expired",
    "reference:text:r audit_case:ref:audit_case:r "
    "saving_kind:enum:refund|rate_correction|waiver|credit_note:r "
    "amount_cents:cents:r verified_on:date recurring:bool",
    transitions=(
        ("identified", "verified"),
        ("identified", "expired"),
        ("verified", "realised"),
        ("verified", "expired"),
    ),
)
CARRIER_INVOICE_CHECK = declare(
    "freight_audit",
    "carrier_invoice_check",
    "queued,checking,matched,exception,cleared",
    "reference:text:r invoice:ref:invoice carrier:ref:carrier "
    "checked_cents:cents:r tolerance_bp:bp lines_checked:count "
    "checked_on:date "
    "result:enum:exact|within_tolerance|overbilled|underbilled",
    transitions=(
        ("queued", "checking"),
        ("checking", "matched"),
        ("checking", "exception"),
        ("exception", "checking"),
        ("exception", "cleared"),
        ("matched", "cleared"),
    ),
)
TARIFF_REFERENCE = declare(
    "freight_audit",
    "tariff_reference",
    "draft,active,superseded,withdrawn",
    "code:text:r carrier:ref:carrier lane:text:r "
    "charge_kind:enum:ocean_freight|bunker|terminal|documentation|demurrage:r "
    "rate_cents:cents:r effective_from:date:r effective_to:date currency:text",
    transitions=(
        ("draft", "active"),
        ("draft", "withdrawn"),
        ("active", "superseded"),
        ("active", "withdrawn"),
    ),
)
AUDIT_RULE = declare(
    "freight_audit",
    "audit_rule",
    "draft,active,suspended,retired",
    "code:text:r "
    "rule_kind:enum:rate_match|duplicate|accessorial_cap|fx_variance:r "
    "threshold_bp:bp:r max_variance_cents:cents "
    "applies_to:enum:ocean|air|road|all:r",
    transitions=(
        ("draft", "active"),
        ("draft", "retired"),
        ("active", "suspended"),
        ("suspended", "active"),
        ("active", "retired"),
        ("suspended", "retired"),
    ),
)
RECOVERY_PAYMENT = declare(
    "freight_audit",
    "recovery_payment",
    "expected,received,allocated,short_paid,waived",
    "reference:text:r overcharge_claim:ref:overcharge_claim:r "
    "amount_cents:cents:r received_on:date "
    "method:enum:bank_transfer|credit_note|offset:r bank_reference:text",
    transitions=(
        ("expected", "received"),
        ("expected", "waived"),
        ("received", "allocated"),
        ("received", "short_paid"),
        ("short_paid", "allocated"),
        ("short_paid", "waived"),
    ),
)

ENTITIES = (
    AUDIT_CASE,
    RATE_DISCREPANCY,
    OVERCHARGE_CLAIM,
    AUDIT_SAVING,
    CARRIER_INVOICE_CHECK,
    TARIFF_REFERENCE,
    AUDIT_RULE,
    RECOVERY_PAYMENT,
)
