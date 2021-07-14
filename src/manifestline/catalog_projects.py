"""Catalogue declarations: projects."""

from manifestline.declarations import declare

PROJECT_CARGO = declare(
    "projects",
    "project_cargo",
    "planned,mobilised,in_transit,delivered,closed",
    "reference:text:r client:text:r origin:text:r destination:text:r heaviest_grams:grams",
)
HEAVY_LIFT = declare(
    "projects",
    "heavy_lift",
    "planned,approved,lifted,completed,cancelled",
    "project_cargo:ref:project_cargo:r description:text:r weight_grams:grams:r "
    "crane_capacity_grams:grams",
    transitions=(
        ("planned", "approved"),
        ("planned", "cancelled"),
        ("approved", "lifted"),
        ("lifted", "completed"),
    ),
)
CHARTER = declare(
    "projects",
    "charter",
    "enquiry,quoted,fixed,sailed,completed",
    "reference:text:r vessel_name:text charterer:text:r laycan_on:date hire_cents:cents",
)
RIGGING_PLAN = declare(
    "projects",
    "rigging_plan",
    "draft,approved,executed,superseded",
    "heavy_lift:ref:heavy_lift:r engineer:text:r approved_on:date",
)
ROUTE_SURVEY = declare(
    "projects",
    "route_survey",
    "booked,in_progress,reported,closed",
    "project_cargo:ref:project_cargo:r surveyor_name:text:r surveyed_on:date",
)
LIFTING_PERMIT = declare(
    "projects",
    "lifting_permit",
    "applied,granted,expired,refused",
    "heavy_lift:ref:heavy_lift:r authority:text:r expires_on:date",
)
PROJECT_MILESTONE = declare(
    "projects",
    "project_milestone",
    "expected,reached,missed,waived",
    "project_cargo:ref:project_cargo:r label:text:r expected_on:date reached_on:date",
)
PROJECT_COST = declare(
    "projects",
    "project_cost",
    "draft,approved,invoiced,waived",
    "project_cargo:ref:project_cargo:r "
    "kind:enum:freight|crane|survey|permit|other:r amount_cents:cents:r",
)

ENTITIES = (
    PROJECT_CARGO,
    HEAVY_LIFT,
    CHARTER,
    RIGGING_PLAN,
    ROUTE_SURVEY,
    LIFTING_PERMIT,
    PROJECT_MILESTONE,
    PROJECT_COST,
)
