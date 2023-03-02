"""Lane checks: seeded findings with exact details."""

from __future__ import annotations

from datetime import date

from conftest import ACTOR
from manifestline import checks
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)


def _move(engine: Engine, entity: str, row: dict, *states: str) -> None:
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)


def test_pharma_quarantined(engine: Engine, seed) -> None:
    row = seed(
        "pharma_shipment",
        reference="PH-Q1",
        product_name="insulin",
        batch_number="B-1",
        storage_class="chilled",
        freight_cents=685000,
    )
    _move(engine, "pharma_shipment", row, "qualified", "in_transit", "quarantined")
    findings = checks.run_check(engine, ACTOR, "pharma-quarantined", today=TODAY)
    assert findings == [
        {
            "check": "pharma-quarantined",
            "entity": "pharma_shipment",
            "id": row["id"],
            "detail": "pharma shipment PH-Q1 quarantined",
        }
    ]


def test_tank_tests_failed(engine: Engine, seed) -> None:
    row = seed("tank_periodic_test", code="TPT-9", test_type="hydraulic")
    _move(engine, "tank_periodic_test", row, "testing", "failed")
    findings = checks.run_check(engine, ACTOR, "tank-tests-failed", today=TODAY)
    assert [f["detail"] for f in findings] == ["tank periodic test TPT-9 failed"]


def test_vehicle_damage_open(engine: Engine, seed) -> None:
    row = seed(
        "vehicle_damage_report",
        reference="VDR-3",
        damage_type="dent",
        severity="major",
        repair_cents=125000,
    )
    findings = checks.run_check(engine, ACTOR, "vehicle-damage-open", today=TODAY)
    assert [f["detail"] for f in findings] == ["vehicle damage VDR-3 still reported"]
    _move(engine, "vehicle_damage_report", row, "assessed", "claimed")
    assert checks.run_check(engine, ACTOR, "vehicle-damage-open", today=TODAY) == []


def test_compound_and_feeder(engine: Engine, seed) -> None:
    compound = seed("compound_storage", code="CS-4", compound_name="North compound")
    _move(engine, "compound_storage", compound, "stored", "overdue")
    feeder = seed("feeder_service", code="FS-2", name="Baltic loop")
    _move(engine, "feeder_service", feeder, "active", "suspended")
    overdue = checks.run_check(engine, ACTOR, "compound-storage-overdue", today=TODAY)
    suspended = checks.run_check(engine, ACTOR, "feeder-services-suspended", today=TODAY)
    assert [f["detail"] for f in overdue] == ["compound storage CS-4 overdue"]
    assert [f["detail"] for f in suspended] == ["feeder service FS-2 suspended"]


def test_bond_guarantee_and_exhibition_stale(engine: Engine, seed) -> None:
    bond = seed(
        "bond_guarantee_record", reference="BG-7", guarantee_cents=5000000, expiry_on="2027-01-15"
    )
    _move(engine, "bond_guarantee_record", bond, "active")
    entry = seed(
        "exhibition_customs_entry",
        reference="ECE-5",
        entry_kind="ata_carnet",
        reexport_due_on="2027-02-01",
    )
    _move(engine, "exhibition_customs_entry", entry, "lodged", "cleared")
    bonds = checks.run_check(engine, ACTOR, "bond-guarantees-expired", today=TODAY)
    entries = checks.run_check(engine, ACTOR, "exhibition-reexports-due", today=TODAY)
    assert [f["detail"] for f in bonds] == ["bond guarantee BG-7 expired 2027-01-15"]
    assert [f["detail"] for f in entries] == ["exhibition entry ECE-5 re-export due 2027-02-01"]


def test_relief_distribution_suspended(engine: Engine, seed) -> None:
    row = seed("relief_distribution_record", reference="RDR-8", beneficiary_count=1200)
    _move(engine, "relief_distribution_record", row, "ongoing", "suspended")
    findings = checks.run_check(engine, ACTOR, "relief-distributions-suspended", today=TODAY)
    assert [f["detail"] for f in findings] == ["relief distribution RDR-8 suspended"]
