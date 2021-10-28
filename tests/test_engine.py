"""Engine CRUD, validation, workflow and audit outcomes."""

import pytest

from conftest import ACTOR, make, make_shipper
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_create_get_list_round_trip(engine: Engine) -> None:
    shipper = make_shipper(engine, credit_limit_cents=500_000)
    assert shipper["state"] == "active"
    assert shipper["credit_limit_cents"] == 500_000
    assert shipper["city"] is None  # unknown stays unknown, never zero
    fetched = engine.get(ACTOR, "shipper", shipper["id"])
    assert fetched["code"] == shipper["code"]
    assert len(engine.list_rows(ACTOR, "shipper")) == 1
    assert engine.list_rows(ACTOR, "shipper", {"state": "closed"}) == []


def test_create_missing_and_unknown_fields(engine: Engine) -> None:
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, "shipper", {"code": "X"})
    assert caught.value.code == "missing_field"
    with pytest.raises(DomainError) as caught:
        engine.create(ACTOR, "shipper", {"code": "X", "name": "N", "country": "EG", "nope": 1})
    assert caught.value.code == "unknown_field"


def test_create_bad_values(engine: Engine) -> None:
    base = {"code": "X1", "name": "N", "country": "EG"}
    with pytest.raises(DomainError):
        engine.create(ACTOR, "shipper", {**base, "credit_limit_cents": 1.5})
    with pytest.raises(DomainError):
        engine.create(ACTOR, "shipper", {**base, "credit_limit_cents": True})
    with pytest.raises(DomainError):
        engine.create(
            ACTOR,
            "booking",
            {
                "reference": "B",
                "shipper": "shipper-999999",
                "mode": "sea",
                "origin": "A",
                "destination": "B",
            },
        )


def test_unique_violation_is_typed(engine: Engine) -> None:
    make_shipper(engine, code="DUP")
    with pytest.raises(DomainError) as caught:
        make_shipper(engine, code="DUP")
    assert caught.value.code == "unique_violation"


def test_update_and_terminal_guard(engine: Engine) -> None:
    shipper = make_shipper(engine)
    updated = engine.update(ACTOR, "shipper", shipper["id"], {"city": "Alexandria"})
    assert updated["city"] == "Alexandria"
    engine.transition(ACTOR, "shipper", shipper["id"], "suspended")
    engine.transition(ACTOR, "shipper", shipper["id"], "closed")
    with pytest.raises(DomainError) as caught:
        engine.update(ACTOR, "shipper", shipper["id"], {"city": "Cairo"})
    assert caught.value.code == "state_conflict"


def test_transition_rules(engine: Engine) -> None:
    booking = make(engine, "booking")
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "booking", booking["id"], "completed")
    assert caught.value.code == "invalid_transition"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "booking", booking["id"], "flying")
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, "booking", "booking-999999", "confirmed")
    assert caught.value.code == "not_found"


def test_get_not_found(engine: Engine) -> None:
    with pytest.raises(DomainError) as caught:
        engine.get(ACTOR, "shipper", "shipper-999999")
    assert caught.value.code == "not_found"


def test_audit_trail_records_mutations(engine: Engine) -> None:
    shipper = make_shipper(engine)
    engine.update(ACTOR, "shipper", shipper["id"], {"city": "Giza"})
    trail = engine.store.audit_trail()
    actions = [row["action"] for row in trail]
    assert actions[:2] == ["update", "create"]
    assert all(row["actor"] == ACTOR for row in trail)
    counts = engine.store.audit_counts()
    assert {row["action"] for row in counts} == {"create", "update"}


def test_find_in_and_aggregates(engine: Engine) -> None:
    first = make_shipper(engine, credit_limit_cents=1000)
    second = make_shipper(engine, credit_limit_cents=2500)
    make_shipper(engine)
    found = engine.find_in(ACTOR, "shipper", "id", [first["id"], second["id"]])
    assert {row["id"] for row in found} == {first["id"], second["id"]}
    total, known = engine.money_totals(ACTOR, "shipper", "credit_limit_cents")
    assert (total, known) == (3500, 2)
    assert engine.group_count(ACTOR, "shipper", "state") == {"active": 3}
    with pytest.raises(DomainError):
        engine.find_in(ACTOR, "shipper", "nope", [1])


def test_actor_required(engine: Engine) -> None:
    with pytest.raises(DomainError) as caught:
        engine.create("", "shipper", {"code": "X", "name": "N", "country": "EG"})
    assert caught.value.code == "actor_required"
    with pytest.raises(DomainError):
        engine.list_rows("  ", "shipper")
