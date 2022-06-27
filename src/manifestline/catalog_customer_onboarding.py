"""Catalogue declarations: customer_onboarding."""

from manifestline.declarations import declare

ONBOARDING_CASE = declare(
    "customer_onboarding",
    "onboarding_case",
    "opened,documents_pending,under_review,approved,rejected",
    "reference:text:r applicant_name:text:r "
    "applicant_kind:enum:shipper|consignee|agent|trader:r country_code:text:r "
    "shipper:ref:shipper opened_on:date expected_monthly_cents:cents risk_bp:bp",
    transitions=(
        ("opened", "documents_pending"),
        ("opened", "under_review"),
        ("documents_pending", "under_review"),
        ("documents_pending", "rejected"),
        ("under_review", "approved"),
        ("under_review", "rejected"),
    ),
)
KYC_DOCUMENT = declare(
    "customer_onboarding",
    "kyc_document",
    "requested,received,verified,rejected,expired",
    "reference:text:r onboarding_case:ref:onboarding_case:r "
    "doc_kind:enum:trade_licence|tax_certificate|passport|bank_statement|articles:r "
    "issued_on:date expires_on:date pages_count:count verification_cents:cents",
    transitions=(
        ("requested", "received"),
        ("requested", "expired"),
        ("received", "verified"),
        ("received", "rejected"),
        ("verified", "expired"),
    ),
)
BENEFICIAL_OWNER = declare(
    "customer_onboarding",
    "beneficial_owner",
    "declared,identity_checked,verified,rejected",
    "code:text:r onboarding_case:ref:onboarding_case owner_name:text:r "
    "nationality_code:text:r ownership_bp:bp:r is_pep:bool declared_on:date "
    "identity_documents_count:count",
    transitions=(
        ("declared", "identity_checked"),
        ("declared", "rejected"),
        ("identity_checked", "verified"),
        ("identity_checked", "rejected"),
    ),
)
CREDIT_ASSESSMENT = declare(
    "customer_onboarding",
    "credit_assessment",
    "requested,scored,approved,declined,expired",
    "reference:text:r onboarding_case:ref:onboarding_case "
    "client_account:ref:client_account score_bp:bp:r "
    "recommended_limit_cents:cents:r assessed_on:date bureau_name:text",
    transitions=(
        ("requested", "scored"),
        ("requested", "declined"),
        ("scored", "approved"),
        ("scored", "declined"),
        ("approved", "expired"),
    ),
)
ONBOARDING_CHECKLIST_ITEM = declare(
    "customer_onboarding",
    "onboarding_checklist_item",
    "pending,in_progress,done,waived,blocked",
    "reference:text:r onboarding_case:ref:onboarding_case:r "
    "item_kind:enum:kyc|sanctions|credit|contract|bank_details|site_visit:r "
    "owner_name:text due_on:date estimated_minutes:count",
    transitions=(
        ("pending", "in_progress"),
        ("pending", "waived"),
        ("pending", "blocked"),
        ("in_progress", "done"),
        ("in_progress", "blocked"),
        ("blocked", "in_progress"),
        ("blocked", "waived"),
    ),
)
SANCTIONS_CLEARANCE = declare(
    "customer_onboarding",
    "sanctions_clearance",
    "requested,screened,cleared,hit_confirmed,expired",
    "reference:text:r onboarding_case:ref:onboarding_case screened_name:text:r "
    "list_kind:enum:ofac|eu|un|uk|internal:r screened_on:date match_count:count "
    "screening_cents:cents",
    transitions=(
        ("requested", "screened"),
        ("screened", "cleared"),
        ("screened", "hit_confirmed"),
        ("cleared", "expired"),
    ),
)
ACCOUNT_ACTIVATION = declare(
    "customer_onboarding",
    "account_activation",
    "prepared,activated,suspended,closed",
    "code:text:r onboarding_case:ref:onboarding_case "
    "client_account:ref:client_account currency:text:r "
    "credit_limit_cents:cents:r activated_on:date users_count:count",
    transitions=(
        ("prepared", "activated"),
        ("prepared", "closed"),
        ("activated", "suspended"),
        ("activated", "closed"),
        ("suspended", "activated"),
        ("suspended", "closed"),
    ),
)
PERIODIC_REVIEW = declare(
    "customer_onboarding",
    "periodic_review",
    "scheduled,in_review,completed,overdue,waived",
    "reference:text:r onboarding_case:ref:onboarding_case "
    "client_account:ref:client_account "
    "review_kind:enum:annual|trigger_event|credit|compliance:r due_on:date:r "
    "completed_on:date findings_count:count review_cents:cents",
    transitions=(
        ("scheduled", "in_review"),
        ("scheduled", "overdue"),
        ("scheduled", "waived"),
        ("in_review", "completed"),
        ("overdue", "in_review"),
        ("overdue", "waived"),
    ),
)

ENTITIES = (
    ONBOARDING_CASE,
    KYC_DOCUMENT,
    BENEFICIAL_OWNER,
    CREDIT_ASSESSMENT,
    ONBOARDING_CHECKLIST_ITEM,
    SANCTIONS_CLEARANCE,
    ACCOUNT_ACTIVATION,
    PERIODIC_REVIEW,
)
