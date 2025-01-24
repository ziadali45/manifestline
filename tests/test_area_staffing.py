"""Outcome tests for the staffing catalogue area."""

import pytest

from conftest import ACTOR, refuses


def test_staff_member_behaviour(engine, seed) -> None:
    row = seed(
        "staff_member",
        code="operator",
        name="Operator Admin",
        role="admin",
        email="operator@example.com",
    )
    assert row["state"] == "active"
    assert row["role"] == "admin"
    with refuses("invalid_transition"):
        engine.transition(ACTOR, "staff_member", row["id"], "active")
    moved = engine.transition(ACTOR, "staff_member", row["id"], "suspended")
    assert moved["state"] == "suspended"


BEHAVIOUR_CASES = (
    ("team", "active>closed", {"code": "TEAM-D1", "name": "team name", "lead": "team lead"}),
    (
        "role_grant",
        "expired>revoked",
        {
            "permission": "role_grant permission",
            "granted_on": "2027-04-03",
            "expires_on": "2027-04-03",
        },
    ),
    (
        "training_record",
        "expired>completed",
        {
            "course": "training_record course",
            "completed_on": "2027-04-04",
            "expires_on": "2027-04-04",
        },
    ),
    (
        "absence_record",
        "rejected>approved",
        {"starts_on": "2027-04-05", "ends_on": "2027-04-05", "kind": "annual"},
    ),
    (
        "performance_review",
        "closed>held",
        {
            "period_label": "performance_review period_label",
            "rating_bp": 322,
            "reviewed_on": "2027-04-06",
        },
    ),
    (
        "delegation",
        "revoked>expired",
        {"scope": "delegation scope", "starts_on": "2027-04-07", "ends_on": "2027-04-07"},
    ),
    (
        "on_call_rota",
        "closed>published",
        {
            "period_label": "on_call_rota period_label",
            "starts_on": "2027-04-08",
            "ends_on": "2027-04-08",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_staffing_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
