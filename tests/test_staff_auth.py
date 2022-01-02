"""Staff bootstrap, roles and authorisation seats."""

import pytest

from conftest import ACTOR, make_shipper
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _register(engine: Engine, actor: str, code: str, role: str) -> dict:
    return engine.create(actor, "staff_member", {"code": code, "name": code.title(), "role": role})


def test_first_staff_must_be_admin(engine: Engine) -> None:
    with pytest.raises(DomainError) as caught:
        _register(engine, ACTOR, "op1", "operator")
    assert caught.value.code == "staff_bootstrap"
    admin = _register(engine, ACTOR, "boss", "admin")
    assert admin["role"] == "admin"


def test_registry_locks_after_bootstrap(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    with pytest.raises(DomainError) as caught:
        _register(engine, ACTOR, "op1", "operator")
    assert caught.value.code == "forbidden"
    _register(engine, "boss", "op1", "operator")
    _register(engine, "boss", "view1", "viewer")


def test_role_permissions(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    _register(engine, "boss", "op1", "operator")
    _register(engine, "boss", "view1", "viewer")
    shipper = engine.create("op1", "shipper", {"code": "S1", "name": "S", "country": "EG"})
    assert engine.get("view1", "shipper", shipper["id"])["code"] == "S1"
    with pytest.raises(DomainError) as caught:
        engine.create("view1", "shipper", {"code": "S2", "name": "S", "country": "EG"})
    assert caught.value.code == "forbidden"
    with pytest.raises(DomainError):
        engine.list_rows("stranger", "shipper")
    with pytest.raises(DomainError):
        engine.authorize("op1", "backup")
    engine.authorize("boss", "backup")


def test_suspended_staff_cannot_act(engine: Engine) -> None:
    _register(engine, ACTOR, "boss", "admin")
    member = _register(engine, "boss", "op1", "operator")
    engine.transition("boss", "staff_member", member["id"], "suspended")
    with pytest.raises(DomainError) as caught:
        make_shipper(engine)
    assert caught.value.code == "forbidden"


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
    with pytest.raises(DomainError) as caught:
        portal.portal_export(engine, "view1", account["id"])
    assert caught.value.code == "forbidden"
