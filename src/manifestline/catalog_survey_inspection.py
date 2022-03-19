"""Catalogue declarations: survey inspection."""

from manifestline.declarations import declare

CARGO_SURVEY = declare(
    "survey_inspection",
    "cargo_survey",
    "instructed,scheduled,attended,reported,cancelled",
    "reference:text:r shipment:ref:shipment "
    "survey_kind:enum:pre_shipment|loading|discharge|damage:r location:text:r "
    "instructed_on:date fee_cents:cents:r",
    transitions=(
        ("instructed", "scheduled"),
        ("instructed", "cancelled"),
        ("scheduled", "attended"),
        ("scheduled", "cancelled"),
        ("attended", "reported"),
    ),
)
SURVEY_INSTRUCTION = declare(
    "survey_inspection",
    "survey_instruction",
    "drafted,sent,acknowledged,completed,withdrawn",
    "reference:text:r cargo_survey:ref:cargo_survey:r instructions:text:r "
    "sent_on:date attend_by_on:date contact:text",
    transitions=(
        ("drafted", "sent"),
        ("drafted", "withdrawn"),
        ("sent", "acknowledged"),
        ("acknowledged", "completed"),
    ),
)
CARGO_SURVEY_REPORT = declare(
    "survey_inspection",
    "cargo_survey_report",
    "drafted,in_review,issued,amended,withdrawn",
    "number:text:r cargo_survey:ref:cargo_survey:r issued_on:date "
    "findings_count:count:r "
    "recommendation:enum:accept|accept_with_remarks|reject|further_inspection:r",
    transitions=(
        ("drafted", "in_review"),
        ("in_review", "issued"),
        ("in_review", "drafted"),
        ("issued", "amended"),
        ("issued", "withdrawn"),
    ),
)
DAMAGE_PHOTO = declare(
    "survey_inspection",
    "damage_photo",
    "captured,reviewed,attached,rejected",
    "reference:text:r cargo_survey:ref:cargo_survey:r "
    "damage_kind:enum:wet|crushed|torn|rust|leakage:r file_name:text:r "
    "captured_on:date severity_bp:bp",
    transitions=(
        ("captured", "reviewed"),
        ("reviewed", "attached"),
        ("reviewed", "rejected"),
    ),
)
QUANTITY_SURVEY = declare(
    "survey_inspection",
    "quantity_survey",
    "instructed,counting,completed,disputed",
    "reference:text:r cargo_survey:ref:cargo_survey:r expected_count:count:r "
    "counted_count:count shortfall_count:count "
    "unit:enum:pieces|cartons|bags|tonnes:r",
    transitions=(
        ("instructed", "counting"),
        ("counting", "completed"),
        ("counting", "disputed"),
        ("disputed", "counting"),
    ),
)
DRAFT_SURVEY = declare(
    "survey_inspection",
    "draft_survey",
    "instructed,initial_reading,final_reading,calculated,issued",
    "reference:text:r shipment:ref:shipment vessel_name:text:r "
    "initial_displacement_grams:grams final_displacement_grams:grams "
    "cargo_grams:grams surveyed_on:date fee_cents:cents",
    transitions=(
        ("instructed", "initial_reading"),
        ("initial_reading", "final_reading"),
        ("final_reading", "calculated"),
        ("calculated", "issued"),
    ),
)
SURVEY_FEE = declare(
    "survey_inspection",
    "survey_fee",
    "quoted,agreed,invoiced,paid,waived",
    "reference:text:r cargo_survey:ref:cargo_survey:r "
    "basis:enum:fixed|hourly|per_tonne:r amount_cents:cents:r "
    "hours_count:count travel_cents:cents",
    transitions=(
        ("quoted", "agreed"),
        ("quoted", "waived"),
        ("agreed", "invoiced"),
        ("invoiced", "paid"),
        ("invoiced", "waived"),
    ),
)
CONDITION_REPORT = declare(
    "survey_inspection",
    "condition_report",
    "drafted,issued,acknowledged,disputed",
    "reference:text:r container:ref:container cargo_survey:ref:cargo_survey "
    "condition:enum:sound|worn|damaged|unfit:r defects_count:count:r "
    "reported_on:date repair_estimate_cents:cents",
    transitions=(
        ("drafted", "issued"),
        ("issued", "acknowledged"),
        ("issued", "disputed"),
        ("disputed", "issued"),
    ),
)

ENTITIES = (
    CARGO_SURVEY,
    SURVEY_INSTRUCTION,
    CARGO_SURVEY_REPORT,
    DAMAGE_PHOTO,
    QUANTITY_SURVEY,
    DRAFT_SURVEY,
    SURVEY_FEE,
    CONDITION_REPORT,
)
