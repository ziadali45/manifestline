"""Catalogue declarations: compliance."""

from manifestline.declarations import declare

SCREENING_CHECK = declare(
    "compliance",
    "screening_check",
    "pending,clear,hit,escalated",
    "party_name:text:r checked_on:date list_name:text:r result_notes:text",
    transitions=(
        ("pending", "clear"),
        ("pending", "hit"),
        ("pending", "escalated"),
        ("hit", "escalated"),
    ),
)
SANCTION_HIT = declare(
    "compliance",
    "sanction_hit",
    "open,confirmed,false_positive,closed",
    "screening_check:ref:screening_check:r matched_name:text:r score_bp:bp reviewed_by:text",
)
RESTRICTED_PARTY = declare(
    "compliance",
    "restricted_party",
    "active,removed",
    "name:text:r country:text reason:text:r listed_on:date",
)
EXPORT_CONTROL = declare(
    "compliance",
    "export_control",
    "assessed,licensed,exempt,refused",
    "shipment:ref:shipment:r control_code:text:r assessed_on:date assessor:text",
)
DANGEROUS_GOODS = declare(
    "compliance",
    "dangerous_goods",
    "declared,approved,rejected,shipped",
    "shipment:ref:shipment:r un_number:text:r hazard_class:text:r "
    "packing_group:enum:i|ii|iii net_grams:grams",
)
DG_DECLARATION = declare(
    "compliance",
    "dg_declaration",
    "draft,signed,accepted,rejected",
    "dangerous_goods:ref:dangerous_goods:r signed_by:text:r signed_on:date",
)
COMPLIANCE_CASE = declare(
    "compliance",
    "compliance_case",
    "open,investigating,closed",
    "subject:text:r "
    "kind:enum:sanctions|export_control|bribery|data_privacy|other:r "
    "opened_on:date owner:text",
)
COMPLIANCE_FINDING = declare(
    "compliance",
    "compliance_finding",
    "open,remediated,accepted_risk,closed",
    "compliance_case:ref:compliance_case:r finding:text:r "
    "severity:enum:low|medium|high|critical:r due_on:date",
)

ENTITIES = (
    SCREENING_CHECK,
    SANCTION_HIT,
    RESTRICTED_PARTY,
    EXPORT_CONTROL,
    DANGEROUS_GOODS,
    DG_DECLARATION,
    COMPLIANCE_CASE,
    COMPLIANCE_FINDING,
)
