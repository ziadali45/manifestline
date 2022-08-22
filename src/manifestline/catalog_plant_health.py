"""Catalogue declarations: plant_health."""

from manifestline.declarations import declare

PLANT_HEALTH_CERTIFICATE_APPLICATION = declare(
    "plant_health",
    "plant_health_certificate_application",
    "draft,submitted,inspection_booked,certified,rejected",
    "reference:text:r shipment:ref:shipment commodity:text:r botanical_name:text "
    "origin_country:text:r destination_country:text:r quantity_grams:grams "
    "fee_cents:cents applied_on:date",
    transitions=(
        "draft>submitted submitted>inspection_booked submitted>rejected "
        "inspection_booked>certified inspection_booked>rejected"
    ),
)
PHYTOSANITARY_INSPECTION = declare(
    "plant_health",
    "phytosanitary_inspection",
    "scheduled,inspecting,passed,failed,retest",
    "plant_health_certificate_application:"
    "ref:plant_health_certificate_application:r code:text:r inspector:text:r "
    "inspected_on:date:r sample_count:count pest_count:count fee_cents:cents",
    transitions=(
        "scheduled>inspecting inspecting>passed inspecting>failed "
        "failed>retest retest>passed retest>failed"
    ),
)
PEST_INTERCEPTION_RECORD = declare(
    "plant_health",
    "pest_interception_record",
    "detected,identified,treated,released,destroyed",
    "phytosanitary_inspection:ref:phytosanitary_inspection:r reference:text:r "
    "pest_name:text:r life_stage:enum:egg|larva|pupa|adult:r specimens:count "
    "treatment_cents:cents intercepted_on:date",
    transitions=(
        "detected>identified identified>treated identified>destroyed "
        "treated>released treated>destroyed"
    ),
)
PLANT_TREATMENT_RECORD = declare(
    "plant_health",
    "plant_treatment_record",
    "planned,in_progress,completed,failed",
    "plant_health_certificate_application:"
    "ref:plant_health_certificate_application:r reference:text:r "
    "treatment_kind:enum:heat|cold|fumigation|irradiation|hot_water:r "
    "duration_minutes:count dose_grams:grams cost_cents:cents treated_on:date",
    transitions="planned>in_progress in_progress>completed in_progress>failed",
)
GROWING_SITE_REGISTRATION = declare(
    "plant_health",
    "growing_site_registration",
    "applied,under_audit,registered,suspended,withdrawn",
    "code:text:r site_name:text:r country:text:r crop:text:r "
    "hectares_count:count audit_fee_cents:cents registered_on:date",
    transitions=(
        "applied>under_audit applied>withdrawn under_audit>registered "
        "under_audit>withdrawn registered>suspended suspended>registered "
        "suspended>withdrawn"
    ),
)
PLANT_PASSPORT_ISSUANCE = declare(
    "plant_health",
    "plant_passport_issuance",
    "prepared,issued,used,voided",
    "growing_site_registration:ref:growing_site_registration:r number:text:r "
    "species:text:r quantity:count fee_cents:cents issued_on:date",
    transitions="prepared>issued prepared>voided issued>used issued>voided",
)
WOOD_PACKAGING_MARK = declare(
    "plant_health",
    "wood_packaging_mark",
    "applied,approved,active,suspended,expired",
    "code:text:r producer_name:text:r "
    "treatment_kind:enum:heat|methyl_bromide:r stamp_code:text:r "
    "pallets_count:count licence_fee_cents:cents valid_until:date",
    transitions=(
        "applied>approved approved>active active>suspended active>expired "
        "suspended>active suspended>expired"
    ),
)
PLANT_HEALTH_NONCOMPLIANCE = declare(
    "plant_health",
    "plant_health_noncompliance",
    "issued,responding,corrected,closed,escalated",
    "plant_health_certificate_application:"
    "ref:plant_health_certificate_application:r reference:text:r "
    "notice_kind:enum:interception|missing_certificate|pest_finding|documentation:r "
    "penalty_cents:cents corrective_days:count issued_on:date",
    transitions=(
        "issued>responding issued>escalated responding>corrected corrected>closed escalated>closed"
    ),
)

ENTITIES = (
    PLANT_HEALTH_CERTIFICATE_APPLICATION,
    PHYTOSANITARY_INSPECTION,
    PEST_INTERCEPTION_RECORD,
    PLANT_TREATMENT_RECORD,
    GROWING_SITE_REGISTRATION,
    PLANT_PASSPORT_ISSUANCE,
    WOOD_PACKAGING_MARK,
    PLANT_HEALTH_NONCOMPLIANCE,
)
