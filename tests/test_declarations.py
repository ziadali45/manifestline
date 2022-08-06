"""Declaration validation and catalogue integrity."""

import pytest

from manifestline import catalog
from manifestline.declarations import Entity, Field, cents, declare, enum, flow, ref, text
from manifestline.errors import DomainError


def test_catalogue_is_valid_and_complete() -> None:
    assert catalog.validate_catalog() == []
    assert len(catalog.ENTITIES) == 312
    assert len(catalog.AREAS) == 39
    for area in catalog.AREAS:
        assert len(catalog.by_area(area)) == 8


def test_unknown_entity_refused() -> None:
    with pytest.raises(DomainError) as caught:
        catalog.entity("warehouse")
    assert caught.value.code == "unknown_entity"


def test_field_validation() -> None:
    with pytest.raises(ValueError):
        Field("Bad Name", "text")
    with pytest.raises(ValueError):
        Field("x", "mystery")
    with pytest.raises(ValueError):
        ref("owner", "")
    with pytest.raises(ValueError):
        enum("mode", ())


def test_entity_validation() -> None:
    with pytest.raises(ValueError):
        Entity(name="thing", area="x", fields=(text("id"),))
    with pytest.raises(ValueError):
        Entity(name="thing", area="x", fields=(text("a"), text("a")))
    with pytest.raises(ValueError):
        Entity(
            name="thing",
            area="x",
            fields=(text("a"),),
            states=("open",),
            transitions=(("open", "gone"),),
        )
    with pytest.raises(ValueError):
        Entity(name="thing", area="x", fields=(text("a"),), unique=("missing",))


def test_flow_and_terminal_states() -> None:
    states, transitions = flow("draft", "sent", "accepted")
    entity = Entity(
        name="thing", area="x", fields=(cents("amount"),), states=states, transitions=transitions
    )
    assert entity.initial_state == "draft"
    assert entity.terminal_states == frozenset({"accepted"})
    assert entity.next_states("draft") == ("sent",)
    assert entity.can_transition("sent", "accepted")
    assert not entity.can_transition("draft", "accepted")


def test_unknown_field_refused() -> None:
    entity = catalog.entity("shipper")
    with pytest.raises(DomainError) as caught:
        entity.field("nope")
    assert caught.value.code == "unknown_field"
    assert entity.has_field("code")
    assert not entity.has_field("nope")


def test_declare_transition_spec_string() -> None:
    entity = declare(
        "demo",
        "demo_thing",
        "open,held,closed,cancelled",
        "code:text:r amount_cents:cents",
        transitions="open>held open>cancelled held>closed held>cancelled",
    )
    assert entity.transitions == (
        ("open", "held"),
        ("open", "cancelled"),
        ("held", "closed"),
        ("held", "cancelled"),
    )
    assert entity.terminal_states == frozenset({"closed", "cancelled"})
    with pytest.raises(ValueError):
        declare("demo", "bad_thing", "open,closed", "code:text:r", transitions="open-closed")
