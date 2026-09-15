"""Staff bootstrap, roles and authorisation seats."""

from datetime import date

import pytest

from conftest import ACTOR, make_shipper, refuses
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _register(engine: Engine, actor: str, code: str, role: str) -> dict:
    return engine.create(actor, "staff_member", {"code": code, "name": code.title(), "role": role})


def test_first_staff_must_be_admin(engine: Engine) -> None:
    with refuses("staff_bootstrap"):
        _register(engine, ACTOR, "op1", "operator")
    admin = _register(engine, ACTOR, "boss", "admin")
    assert admin["role"] == "admin"


def test_registry_locks_after_bootstrap(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    with refuses("forbidden"):
        _register(engine, ACTOR, "op1", "operator")
    _register(engine, "boss", "op1", "operator")
    _register(engine, "boss", "view1", "viewer")


def test_role_permissions(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    _register(engine, "boss", "op1", "operator")
    _register(engine, "boss", "view1", "viewer")
    shipper = engine.create("op1", "shipper", {"code": "S1", "name": "S", "country": "EG"})
    assert engine.get("view1", "shipper", shipper["id"])["code"] == "S1"
    with refuses("forbidden"):
        engine.create("view1", "shipper", {"code": "S2", "name": "S", "country": "EG"})
    with pytest.raises(DomainError):
        engine.list_rows("stranger", "shipper")
    with pytest.raises(DomainError):
        engine.authorize("op1", "backup")
    engine.authorize("boss", "backup")


def test_suspended_staff_cannot_act(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    member = _register(engine, "boss", "op1", "operator")
    engine.transition("boss", "staff_member", member["id"], "suspended")
    with refuses("forbidden"):
        make_shipper(engine)


def test_portal_export_seat_excludes_viewer(engine: Engine) -> None:
    from manifestline import portal

    _register(engine, ACTOR, "boss", "admin")
    _register(engine, "boss", "op1", "operator")
    _register(engine, "boss", "view1", "viewer")
    shipper = engine.create("op1", "shipper", {"code": "S9", "name": "S", "country": "EG"})
    account = engine.create(
        "op1",
        "client_account",
        {"code": "ACC-9", "shipper": shipper["id"], "currency": "USD"},
    )
    payload = portal.portal_export(engine, "op1", account["id"])
    assert payload["client_account"]["code"] == "ACC-9"
    with refuses("forbidden"):
        portal.portal_export(engine, "view1", account["id"])


def test_read_seat_authorises_once_per_run(engine: Engine) -> None:
    from manifestline import checks, reports

    _register(engine, ACTOR, "boss", "admin")
    _register(engine, "boss", "view1", "viewer")
    scans = 0
    original = engine.store.find

    def counting(entity, filters, limit=None):  # type: ignore[no-untyped-def]
        nonlocal scans
        if entity.name == "staff_member":
            scans += 1
        return original(entity, filters, limit=limit)

    engine.store.find = counting  # type: ignore[method-assign]
    result = reports.run_report(engine, "view1", "catalogue-summary", today=date(2027, 1, 15))
    assert result["entities"] > 0
    assert scans == 1
    scans = 0

    checks.run_all(engine, "view1", today=date(2027, 1, 15))
    assert scans == 1


def test_read_seat_does_not_cover_other_actors(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    _register(engine, "boss", "view1", "viewer")
    with engine.read_seat("view1"):
        engine.authorize_read("view1")
        with refuses("forbidden"):
            engine.authorize_read("stranger")
        with engine.read_seat("view1"):
            engine.authorize_read("view1")
    with refuses("forbidden"):
        reports_run_stranger(engine)


def reports_run_stranger(engine: Engine) -> None:
    from manifestline import reports

    reports.run_report(engine, "stranger", "catalogue-summary", today=date(2027, 1, 15))


def test_read_seat_rechecks_after_mid_run_suspension(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    viewer = _register(engine, "boss", "view1", "viewer")
    shipper = engine.create("boss", "shipper", {"code": "S9", "name": "S", "country": "EG"})
    with engine.read_seat("view1"):
        assert engine.get("view1", "shipper", shipper["id"])["code"] == "S9"
        engine.transition("boss", "staff_member", viewer["id"], "suspended")
        with refuses("forbidden"):
            engine.get("view1", "shipper", shipper["id"])


def test_operator_cannot_escalate_own_role(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    member = _register(engine, "boss", "op1", "operator")
    with refuses("forbidden"):
        engine.update("op1", "staff_member", member["id"], {"role": "admin"})
    with refuses("forbidden"):
        engine.transition("op1", "staff_member", member["id"], "suspended")
    with refuses("forbidden"):
        engine.write_derived("op1", "staff_member", member["id"], {"role": "admin"})
    assert engine.get("boss", "staff_member", member["id"])["role"] == "operator"
    engine.update("boss", "staff_member", member["id"], {"name": "Operator One"})


def test_bootstrap_admin_needs_an_actor(engine: Engine) -> None:
    with refuses("actor_required"):
        engine.create("  ", "staff_member", {"code": "boss", "name": "Boss", "role": "admin"})


def test_write_derived_staff_change_bumps_generation(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    viewer = _register(engine, "boss", "view1", "viewer")
    before = engine._staff_generation
    engine.write_derived("boss", "staff_member", viewer["id"], {"role": "operator"})
    assert engine._staff_generation == before + 1
