"""Outcome tests for the staffing catalogue area."""

import pytest

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_staff_member_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "staff_member",
        code="operator",
        name="Operator Admin",
        role="admin",
        email="operator@example.com",
    )
    assert row["state"] == "active"
    assert row["role"] == "admin"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "staff_member", row["id"], "active")
    assert caught.value.code == "invalid_transition"
    moved = engine.transition(ACTOR, "staff_member", row["id"], "suspended")
    assert moved["state"] == "suspended"


def test_team_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "team",
        {"code": "TEAM-D1", "name": "team name", "lead": "team lead"},
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_role_grant_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "role_grant",
        {
            "permission": "role_grant permission",
            "granted_on": "2027-04-03",
            "expires_on": "2027-04-03",
        },
        invalid="expired",
        valid="revoked",
    )


def test_training_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "training_record",
        {
            "course": "training_record course",
            "completed_on": "2027-04-04",
            "expires_on": "2027-04-04",
        },
        invalid="expired",
        valid="completed",
    )


def test_absence_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "absence_record",
        {"starts_on": "2027-04-05", "ends_on": "2027-04-05", "kind": "annual"},
        invalid="rejected",
        valid="approved",
    )


def test_performance_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "performance_review",
        {
            "period_label": "performance_review period_label",
            "rating_bp": 322,
            "reviewed_on": "2027-04-06",
        },
        invalid="closed",
        valid="held",
    )


def test_delegation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "delegation",
        {"scope": "delegation scope", "starts_on": "2027-04-07", "ends_on": "2027-04-07"},
        invalid="revoked",
        valid="expired",
    )


def test_on_call_rota_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "on_call_rota",
        {
            "period_label": "on_call_rota period_label",
            "starts_on": "2027-04-08",
            "ends_on": "2027-04-08",
        },
        invalid="closed",
        valid="published",
    )
