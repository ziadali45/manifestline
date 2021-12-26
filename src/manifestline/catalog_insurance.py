"""Catalogue declarations: insurance."""

from manifestline.declarations import declare

INSURANCE_POLICY = declare(
    "insurance",
    "insurance_policy",
    "draft,active,expired,cancelled",
    "number:text:r shipment:ref:shipment insurer:text:r declared_cents:cents "
    "premium_cents:cents starts_on:date ends_on:date",
)
INSURANCE_CLAIM = declare(
    "insurance",
    "insurance_claim",
    "reported,assessed,approved,paid,rejected",
    "reference:text:r insurance_policy:ref:insurance_policy:r "
    "claimed_cents:cents:r reported_on:date incident:text",
    transitions=(
        ("reported", "assessed"),
        ("assessed", "approved"),
        ("assessed", "rejected"),
        ("approved", "paid"),
    ),
)
CLAIM_ASSESSMENT = declare(
    "insurance",
    "claim_assessment",
    "open,completed,disputed",
    "insurance_claim:ref:insurance_claim:r assessed_cents:cents assessor:text assessed_on:date",
)
SURVEYOR = declare(
    "insurance",
    "surveyor",
    "active,suspended,closed",
    "code:text:r name:text:r firm:text country:text email:text",
)
SURVEY_REPORT = declare(
    "insurance",
    "survey_report",
    "draft,issued,superseded",
    "reference:text:r insurance_claim:ref:insurance_claim surveyor:ref:surveyor:r "
    "issued_on:date findings:text",
)
SUBROGATION = declare(
    "insurance",
    "subrogation",
    "open,pursuing,recovered,written_off",
    "insurance_claim:ref:insurance_claim:r target_party:text:r amount_cents:cents "
    "recovered_cents:cents",
)
COVERAGE_CLAUSE = declare(
    "insurance",
    "coverage_clause",
    "active,retired",
    "code:text:r title:text:r wording:text:r",
)
DEDUCTIBLE_RECORD = declare(
    "insurance",
    "deductible_record",
    "applied,waived,closed",
    "insurance_claim:ref:insurance_claim:r amount_cents:cents:r",
)

ENTITIES = (
    INSURANCE_POLICY,
    INSURANCE_CLAIM,
    CLAIM_ASSESSMENT,
    SURVEYOR,
    SURVEY_REPORT,
    SUBROGATION,
    COVERAGE_CLAUSE,
    DEDUCTIBLE_RECORD,
)
