"""SQL aggregate primitives: group/field totals, projection, ref sets."""

import pytest

from conftest import ACTOR, make, make_shipment
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _charge(engine: Engine, shipment_id: str, kind: str, amount: int, cost: int) -> str:
    row = engine.create(
        ACTOR,
        "charge",
        {
            "shipment": shipment_id,
            "kind": kind,
            "amount_cents": amount,
            "cost_cents": cost,
        },
    )
    return str(row["id"])


def test_group_totals_excludes_waived(engine: Engine) -> None:
    shipment = make_shipment(engine)
    _charge(engine, shipment["id"], "freight", 1000, 700)
    _charge(engine, shipment["id"], "freight", 500, 300)
    waived = _charge(engine, shipment["id"], "handling", 999, 1)
    engine.transition(ACTOR, "charge", waived, "waived")
    totals = engine.group_totals(
        ACTOR, "charge", "kind", "amount_cents", exclude_states=("waived",)
    )
    assert totals == {"freight": 1500}


def test_group_totals_include_states(engine: Engine) -> None:
    shipment = make_shipment(engine)
    first = _charge(engine, shipment["id"], "freight", 1000, 700)
    _charge(engine, shipment["id"], "freight", 500, 300)
    engine.transition(ACTOR, "charge", first, "approved")
    totals = engine.group_totals(
        ACTOR, "charge", "kind", "cost_cents", include_states=("approved",)
    )
    assert totals == {"freight": 700}


def test_field_totals_one_pass(engine: Engine) -> None:
    shipment = make_shipment(engine)
    _charge(engine, shipment["id"], "freight", 1000, 700)
    _charge(engine, shipment["id"], "customs", 250, 200)
    totals = engine.field_totals(ACTOR, "charge", ("amount_cents", "cost_cents"))
    assert totals == {"amount_cents": 1250, "cost_cents": 900}


def test_field_totals_empty_table_is_zero(engine: Engine) -> None:
    assert engine.field_totals(ACTOR, "charge", ("amount_cents",)) == {"amount_cents": 0}


def test_project_narrow_columns(engine: Engine) -> None:
    shipment = make_shipment(engine)
    _charge(engine, shipment["id"], "freight", 1000, 700)
    rows = engine.project(ACTOR, "charge", ("id", "kind"), {"state": "draft"})
    assert len(rows) == 1
    assert set(rows[0]) == {"id", "kind"}
    assert rows[0]["kind"] == "freight"


def test_ref_set_distinct(engine: Engine) -> None:
    first = make_shipment(engine)
    second = make_shipment(engine)
    _charge(engine, first["id"], "freight", 100, 50)
    _charge(engine, first["id"], "customs", 100, 50)
    _charge(engine, second["id"], "freight", 100, 50)
    assert engine.ref_set(ACTOR, "charge", "shipment") == {first["id"], second["id"]}


def test_aggregate_unknown_field_refused(engine: Engine) -> None:
    with pytest.raises(DomainError) as caught:
        engine.group_totals(ACTOR, "charge", "nope", "amount_cents")
    assert caught.value.code == "unknown_field"
    with pytest.raises(DomainError):
        engine.project(ACTOR, "charge", ("id", "nope"))
    with pytest.raises(DomainError):
        engine.ref_set(ACTOR, "charge", "nope")


def test_aggregates_require_read_seat(engine: Engine) -> None:
    make(engine, "staff_member")
    with pytest.raises(DomainError):
        engine.group_totals("stranger", "charge", "kind", "amount_cents")
