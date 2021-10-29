"""Engine depth: exhaustive listing, derived writes, failure injection."""

import pytest

from conftest import ACTOR, make, make_invoice, make_shipper
from manifestline import services
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_exhaustive_listing_past_page(engine: Engine) -> None:
    for index in range(30):
        make_shipper(engine, code=f"S{index:03d}")
    rows = engine.list_rows(ACTOR, "shipper")
    assert len(rows) == 30
    assert rows[0]["code"] == "S000"
    assert rows[-1]["code"] == "S029"


def test_write_derived_validates_and_audits(engine: Engine) -> None:
    invoice = make_invoice(engine)
    updated = engine.write_derived(ACTOR, "invoice", invoice["id"], {"total_cents": 123_456})
    assert updated["total_cents"] == 123_456
    actions = [row["action"] for row in engine.store.audit_trail()]
    assert "derive" in actions
    with pytest.raises(DomainError):
        engine.write_derived(ACTOR, "invoice", invoice["id"], {"nope": 1})
    with pytest.raises(DomainError):
        engine.write_derived(ACTOR, "invoice", "invoice-999999", {"total_cents": 1})


def test_failed_service_rolls_back(engine: Engine) -> None:
    """A payment that fails validation leaves no payment row behind."""
    invoice = make_invoice(engine, total_cents=100_000)
    services.issue_invoice(engine, ACTOR, invoice["id"])
    with pytest.raises(DomainError):
        services.record_payment(
            engine, ACTOR, invoice["id"], 50_000, paid_on="not-a-date", method="cash"
        )
    assert engine.list_rows(ACTOR, "payment") == []
    current = engine.get(ACTOR, "invoice", invoice["id"])
    assert current["state"] == "issued"
    assert (current["paid_cents"] or 0) == 0


def test_enum_and_minimum_validation(engine: Engine) -> None:
    shipper = make_shipper(engine)
    with pytest.raises(DomainError) as caught:
        engine.create(
            ACTOR,
            "booking",
            {
                "reference": "B-X",
                "shipper": shipper["id"],
                "mode": "teleport",
                "origin": "A",
                "destination": "B",
            },
        )
    assert caught.value.code == "bad_value"
    with pytest.raises(DomainError):
        engine.create(
            ACTOR,
            "booking",
            {
                "reference": "B-Y",
                "shipper": shipper["id"],
                "mode": "sea",
                "origin": "A",
                "destination": "B",
                "pieces": -1,
            },
        )


def test_date_validation(engine: Engine) -> None:
    with pytest.raises(DomainError):
        make(engine, "booking", ready_on="2027-13-40")


def test_all_rows_passes_read_seat(engine: Engine) -> None:
    engine.create(ACTOR, "staff_member", {"code": "boss", "name": "Boss", "role": "admin"})
    with pytest.raises(DomainError) as caught:
        engine.all_rows("stranger", "shipper")
    assert caught.value.code == "forbidden"
    assert engine.all_rows("boss", "shipper") == []
