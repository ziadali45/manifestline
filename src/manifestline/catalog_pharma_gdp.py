"""Catalogue declarations: pharma_gdp."""

from manifestline.declarations import declare

PHARMA_SHIPMENT = declare(
    "pharma_gdp",
    "pharma_shipment",
    "planned,qualified,in_transit,delivered,quarantined,rejected",
    "reference:text:r shipment:ref:shipment product_name:text:r "
    "batch_number:text:r storage_class:enum:ambient|chilled|frozen|ultra_low:r "
    "pallet_count:count:r freight_cents:cents dispatch_on:date expiry_on:date",
    transitions="planned>qualified planned>rejected qualified>in_transit "
    "in_transit>delivered in_transit>quarantined quarantined>delivered "
    "quarantined>rejected",
)
GDP_QUALIFICATION = declare(
    "pharma_gdp",
    "gdp_qualification",
    "scheduled,in_progress,qualified,failed,expired",
    "pharma_shipment:ref:pharma_shipment:r code:text:r lane:text:r protocol:text "
    "qualified_on:date valid_until:date fee_cents:cents",
    transitions="scheduled>in_progress in_progress>qualified in_progress>failed qualified>expired",
)
TEMPERATURE_MAPPING = declare(
    "pharma_gdp",
    "temperature_mapping",
    "planned,mapping,analysed,approved,rejected",
    "code:text:r facility:text:r sensor_count:count:r warmest_celsius:text "
    "coldest_celsius:text cost_cents:cents mapped_on:date",
    transitions="planned>mapping mapping>analysed analysed>approved analysed>rejected",
)
EXCURSION_ASSESSMENT = declare(
    "pharma_gdp",
    "excursion_assessment",
    "raised,assessing,released,rejected,closed",
    "pharma_shipment:ref:pharma_shipment:r reference:text:r "
    "excursion_minutes:count:r peak_celsius:text assessor:text "
    "cargo_value_cents:cents raised_on:date",
    transitions="raised>assessing assessing>released assessing>rejected released>closed "
    "rejected>closed",
)
BATCH_RELEASE = declare(
    "pharma_gdp",
    "batch_release",
    "pending,under_review,released,blocked",
    "pharma_shipment:ref:pharma_shipment:r code:text:r batch_number:text:r "
    "quantity_units:count value_cents:cents released_on:date",
    transitions="pending>under_review under_review>released under_review>blocked "
    "blocked>under_review",
)
VALIDATION_STUDY = declare(
    "pharma_gdp",
    "validation_study",
    "drafted,executing,reported,approved,failed",
    "code:text:r origin:text:r destination:text:r run_count:count success_bp:bp "
    "cost_cents:cents started_on:date",
    transitions="drafted>executing executing>reported executing>failed reported>approved",
)
STABILITY_BUDGET = declare(
    "pharma_gdp",
    "stability_budget",
    "active,consumed,exceeded,closed",
    "pharma_shipment:ref:pharma_shipment:r code:text:r allowed_hours:count:r "
    "consumed_hours:count remaining_bp:bp opened_on:date",
    transitions="active>consumed active>exceeded consumed>closed exceeded>closed",
)
GDP_AUDIT = declare(
    "pharma_gdp",
    "gdp_audit",
    "scheduled,conducted,findings_open,closed",
    "code:text:r site_name:text:r auditor:text finding_count:count "
    "fee_cents:cents audited_on:date next_due_on:date",
    transitions="scheduled>conducted conducted>findings_open conducted>closed findings_open>closed",
)

ENTITIES = (
    PHARMA_SHIPMENT,
    GDP_QUALIFICATION,
    TEMPERATURE_MAPPING,
    EXCURSION_ASSESSMENT,
    BATCH_RELEASE,
    VALIDATION_STUDY,
    STABILITY_BUDGET,
    GDP_AUDIT,
)
