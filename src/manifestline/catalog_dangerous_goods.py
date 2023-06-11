"""Catalogue declarations: dangerous_goods."""

from manifestline.declarations import declare

HAZMAT_CONSIGNMENT = declare(
    "hazmat_consignment",
    "declared,accepted,loaded,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "hazard_class:enum:explosives|gases|flammable|oxidising|toxic|corrosive|misc:r "
    "un_number:text:r packing_group:enum:I|II|III|none net_mass_grams:grams "
    "freight_cents:cents load_on:date",
    transitions="declared>accepted declared>cancelled accepted>loaded "
    "accepted>cancelled loaded>in_transit in_transit>delivered",
)
DG_CLASSIFICATION_REVIEW = declare(
    "dg_classification_review",
    "requested,under_review,confirmed,reclassified",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r "
    "substance_name:text:r subsidiary_risk:text review_fee_cents:cents "
    "reviewed_on:date flashpoint_celsius:text",
    transitions="requested>under_review under_review>confirmed under_review>reclassified",
)
HAZMAT_PACKAGE_CHECK = declare(
    "hazmat_package_check",
    "scheduled,inspected,passed,failed,rectified",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r "
    "package_type:enum:drum|jerrican|box|ibc|cylinder:r package_count:count "
    "defect_count:count check_fee_cents:cents checked_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed "
    "failed>rectified rectified>passed",
)
DG_SEGREGATION_PLAN = declare(
    "dg_segregation_plan",
    "drafted,approved,applied,superseded",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r "
    "stowage_category:enum:a|b|c|d|e:r separation_metres:count "
    "incompatible_count:count planning_cents:cents planned_on:date",
    transitions="drafted>approved approved>applied applied>superseded",
)
DG_PLACARD_RECORD = declare(
    "dg_placard_record",
    "ordered,printed,affixed,removed",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r placard_class:text:r "
    "placard_count:count label_cents:cents affixed_on:date",
    transitions="ordered>printed printed>affixed affixed>removed",
)
DG_EMERGENCY_RESPONSE = declare(
    "dg_emergency_response",
    "raised,responding,contained,closed",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r "
    "incident_type:enum:leak|fire|spill|vapour|damage:r response_minutes:count "
    "cleanup_cents:cents raised_on:date",
    transitions="raised>responding responding>contained contained>closed",
)
DG_COMPETENCY_RECORD = declare(
    "dg_competency_record",
    "enrolled,trained,assessed,certified,expired",
    "hazmat_consignment:ref:hazmat_consignment:r code:text:r trainee_name:text:r "
    "course_hours:count score_bp:bp course_cents:cents assessed_on:date",
    transitions="enrolled>trained trained>assessed assessed>certified certified>expired",
)
DG_ACCEPTANCE_CHECK = declare(
    "dg_acceptance_check",
    "pending,checked,accepted,rejected",
    "hazmat_consignment:ref:hazmat_consignment:r container:ref:container "
    "code:text:r document_count:count discrepancy_count:count "
    "acceptance_cents:cents checked_on:date",
    transitions="pending>checked checked>accepted checked>rejected",
)

ENTITIES = (
    HAZMAT_CONSIGNMENT,
    DG_CLASSIFICATION_REVIEW,
    HAZMAT_PACKAGE_CHECK,
    DG_SEGREGATION_PLAN,
    DG_PLACARD_RECORD,
    DG_EMERGENCY_RESPONSE,
    DG_COMPETENCY_RECORD,
    DG_ACCEPTANCE_CHECK,
)
