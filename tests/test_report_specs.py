"""Report spec-table semantics: each entry shape over seeded rows."""

from __future__ import annotations

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.report_specs import spec_registry

SPECS = {
    "demo-book": (
        "by_state=count:reefer_booking.state",
        "freight_by_commodity=totals:reefer_booking.commodity:freight_cents",
        "incident_totals=field_totals:reefer_alarm(repair_cents):cleared",
        "freight=money:reefer_booking.freight_cents",
    ),
}


def test_spec_report_exact(engine: Engine) -> None:
    make(engine, "reefer_booking", reference="RB-S1", commodity="peas", freight_cents=1000)
    make(engine, "reefer_booking", reference="RB-S2", commodity="peas", freight_cents=2500)
    result = spec_registry(SPECS)["demo-book"](engine, ACTOR)
    assert result == {
        "by_state": {"requested": 2},
        "freight_by_commodity": {"peas": 3500},
        "incident_totals": {"repair_cents": 0},
        "freight": 3500,
        "freight_known": 2,
    }


def test_spec_registry_refuses_duplicates_and_bad_kinds(engine: Engine) -> None:
    with pytest.raises(DomainError):
        spec_registry((("demo-book", ()), ("demo-book", ())))
    for malformed in (
        "x=nope:reefer_booking.state",
        "x=count:reefer_booking",
        "x=totals:reefer_booking.commodity",
        "x=field_totals:reefer_alarm()",
        "not an entry",
    ):
        with pytest.raises(DomainError):
            spec_registry({"bad": (malformed,)})
