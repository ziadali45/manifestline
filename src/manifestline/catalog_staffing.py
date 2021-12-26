"""Catalogue declarations: staffing."""

from manifestline.declarations import declare

STAFF_MEMBER = declare(
    "staffing",
    "staff_member",
    "active,suspended,left",
    "code:text:r name:text:r role:enum:admin|operator|viewer:r email:text team:text",
    transitions=(
        ("active", "suspended"),
        ("active", "left"),
        ("suspended", "active"),
        ("suspended", "left"),
    ),
)
TEAM = declare(
    "staffing",
    "team",
    "active,closed",
    "code:text:r name:text:r lead:text",
)
ROLE_GRANT = declare(
    "staffing",
    "role_grant",
    "active,revoked,expired",
    "staff_member:ref:staff_member:r permission:text:r granted_on:date expires_on:date",
)
TRAINING_RECORD = declare(
    "staffing",
    "training_record",
    "booked,completed,expired",
    "staff_member:ref:staff_member:r course:text:r completed_on:date expires_on:date",
)
ABSENCE_RECORD = declare(
    "staffing",
    "absence_record",
    "requested,approved,rejected,taken",
    "staff_member:ref:staff_member:r starts_on:date:r ends_on:date:r kind:enum:annual|sick|other:r",
)
PERFORMANCE_REVIEW = declare(
    "staffing",
    "performance_review",
    "scheduled,held,closed",
    "staff_member:ref:staff_member:r period_label:text:r rating_bp:bp reviewed_on:date",
)
DELEGATION = declare(
    "staffing",
    "delegation",
    "active,expired,revoked",
    "from_member:ref:staff_member:r to_member:ref:staff_member:r scope:text:r "
    "starts_on:date ends_on:date",
)
ON_CALL_ROTA = declare(
    "staffing",
    "on_call_rota",
    "draft,published,closed",
    "period_label:text:r staff_member:ref:staff_member:r starts_on:date ends_on:date",
)

ENTITIES = (
    STAFF_MEMBER,
    TEAM,
    ROLE_GRANT,
    TRAINING_RECORD,
    ABSENCE_RECORD,
    PERFORMANCE_REVIEW,
    DELEGATION,
    ON_CALL_ROTA,
)
