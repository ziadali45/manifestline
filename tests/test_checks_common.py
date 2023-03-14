"""Check spec-table semantics: state, stale and missing-ref rows."""

from __future__ import annotations

from datetime import date

import pytest

from conftest import ACTOR, make
from manifestline.checks_common import check_registry
from manifestline.engine import Engine
from manifestline.errors import DomainError

SPECS = (
    (
        "state",
        "alarms-escalated",
        "reefer_alarm",
        ("escalated",),
        "{severity} alarm escalated",
        ("severity",),
    ),
    (
        "stale",
        "licences-expired",
        "export_licence",
        ("granted",),
        "valid_to",
        "licence {number} expired {valid_to} still granted",
        ("number",),
        0,
    ),
    (
        "missing_ref",
        "bookings-without-shipment",
        "booking",
        ("confirmed",),
        "shipment",
        "booking",
        "confirmed booking has no shipment",
    ),
)
TODAY = date(2027, 6, 1)


def test_check_specs_exact(engine: Engine) -> None:
    alarm = make(engine, "reefer_alarm", severity="critical")
    engine.transition(ACTOR, "reefer_alarm", alarm["id"], "escalated")
    licence = make(engine, "export_licence", valid_to="2027-01-01")
    for target in ("under_review", "granted"):
        engine.transition(ACTOR, "export_licence", licence["id"], target)
    registry = check_registry(SPECS)
    assert registry["alarms-escalated"](engine, ACTOR, TODAY) == [
        {
            "check": "alarms-escalated",
            "entity": "reefer_alarm",
            "id": alarm["id"],
            "detail": "critical alarm escalated",
        }
    ]
    expired = registry["licences-expired"](engine, ACTOR, TODAY)
    assert len(expired) == 1 and "expired 2027-01-01" in expired[0]["detail"]
    assert registry["bookings-without-shipment"](engine, ACTOR, TODAY) == []


def test_check_registry_refuses_bad_specs() -> None:
    with pytest.raises(DomainError):
        check_registry((("nope", "x"),))
    with pytest.raises(DomainError):
        check_registry((SPECS[0], SPECS[0]))
