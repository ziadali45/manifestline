"""Import/export quarantine, backup/restore, portal scoping, diary."""

import json
import os
import stat
from datetime import date
from pathlib import Path

import pytest

from conftest import ACTOR, make_shipment, make_shipper, refuses
from manifestline import backup, diary, portal, porting
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_import_quarantine_partial(engine: Engine) -> None:
    rows = [
        {"code": "OK1", "name": "One", "country": "EG"},
        {"code": "BAD", "name": "Two"},  # missing country: schema violation
        {"code": "OK1", "name": "Dup", "country": "EG"},  # unique violation
        {"code": "OK2", "name": "Three", "country": "DE", "surprise": 1},
    ]
    result = porting.import_rows(engine, ACTOR, "shipper", rows)
    assert len(result["landed"]) == 1
    codes = [item["code"] for item in result["quarantined"]]
    assert codes == ["schema_violation", "unique_violation", "schema_violation"]
    assert len(engine.list_rows(ACTOR, "shipper")) == 1


def test_export_and_parse_import_text(engine: Engine) -> None:
    make_shipper(engine, code="EXP")
    payload = porting.export_entity(engine, ACTOR, "shipper")
    assert payload["entity"] == "shipper"
    assert payload["records"][0]["code"] == "EXP"
    rows = porting.parse_import_text(json.dumps(payload), max_bytes=10_000)
    assert len(rows) == 1
    with pytest.raises(DomainError):
        porting.parse_import_text("not json", max_bytes=10_000)
    with refuses("too_large"):
        porting.parse_import_text("x" * 100, max_bytes=10)


def test_backup_restore_round_trip(engine: Engine, tmp_path: Path) -> None:
    shipper = make_shipper(engine, code="BKP")
    dest = tmp_path / "backup.db"
    backup.create_backup(engine, ACTOR, dest)
    assert dest.exists()
    if os.name == "posix":
        assert stat.S_IMODE(dest.stat().st_mode) == 0o600
    with pytest.raises(DomainError):
        backup.create_backup(engine, ACTOR, dest)
    make_shipper(engine, code="AFTER")
    assert len(engine.list_rows(ACTOR, "shipper")) == 2
    backup.restore_backup(engine, ACTOR, dest)
    rows = engine.list_rows(ACTOR, "shipper")
    assert [row["code"] for row in rows] == ["BKP"]
    assert engine.get(ACTOR, "shipper", shipper["id"])["code"] == "BKP"
    actions = [row["action"] for row in engine.store.audit_trail()]
    assert "backup.restore" in actions


def test_backup_requires_permission(engine: Engine, tmp_path: Path) -> None:
    engine.create(ACTOR, "staff_member", {"code": "boss", "name": "Boss", "role": "admin"})
    engine.create("boss", "staff_member", {"code": "op1", "name": "Op", "role": "operator"})
    with refuses("forbidden"):
        backup.create_backup(engine, "op1", tmp_path / "b.db")
    with pytest.raises(DomainError):
        backup.restore_backup(engine, "boss", tmp_path / "missing.db")


def test_portal_export_scoped(engine: Engine) -> None:
    mine = make_shipment(engine)
    other = make_shipment(engine)
    account = engine.create(
        ACTOR, "client_account", {"code": "ACC-P", "shipper": mine["shipper"], "currency": "USD"}
    )
    engine.create(
        ACTOR,
        "document",
        {"reference": "DOC-MINE", "shipment": mine["id"], "doc_type": "bill_of_lading"},
    )
    engine.create(
        ACTOR,
        "document",
        {"reference": "DOC-OTHER", "shipment": other["id"], "doc_type": "bill_of_lading"},
    )
    payload = portal.portal_export(engine, ACTOR, account["id"])
    assert [row["id"] for row in payload["shipments"]] == [mine["id"]]
    assert [row["reference"] for row in payload["documents"]] == ["DOC-MINE"]


def test_share_document_scope_guard(engine: Engine) -> None:
    mine = make_shipment(engine)
    other = make_shipment(engine)
    account = engine.create(
        ACTOR, "client_account", {"code": "ACC-S", "shipper": mine["shipper"], "currency": "USD"}
    )
    user = engine.create(
        ACTOR, "portal_user", {"email": "client@example.com", "client_account": account["id"]}
    )
    own_doc = engine.create(
        ACTOR,
        "document",
        {"reference": "DOC-OWN", "shipment": mine["id"], "doc_type": "packing_list"},
    )
    other_doc = engine.create(
        ACTOR,
        "document",
        {"reference": "DOC-FOREIGN", "shipment": other["id"], "doc_type": "packing_list"},
    )
    shared = portal.share_document(engine, ACTOR, own_doc["id"], user["id"], shared_on="2027-01-10")
    assert shared["state"] == "shared"
    with refuses("forbidden"):
        portal.share_document(engine, ACTOR, other_doc["id"], user["id"], shared_on="2027-01-10")


def test_diary_entries_and_summary(engine: Engine) -> None:
    booking = engine.create(
        ACTOR,
        "booking",
        {
            "reference": "B-DIARY",
            "shipper": make_shipper(engine)["id"],
            "mode": "sea",
            "origin": "EGALY",
            "destination": "DEHAM",
            "ready_on": "2027-01-10",
        },
    )
    entries = diary.diary(engine, ACTOR, today=date(2027, 1, 15))
    mine = [e for e in entries if e["id"] == booking["id"]]
    assert mine and mine[0]["overdue"] is True
    summary = diary.diary_summary(engine, ACTOR, today=date(2027, 1, 15))
    assert summary["total"] >= 1
    assert summary["overdue"] >= 1


def test_import_raw_database_error_quarantines_one_row(engine: Engine) -> None:
    import sqlite3

    original = engine.create

    def flaky(actor, entity_name, payload):  # type: ignore[no-untyped-def]
        if payload.get("code") == "BOOM":
            raise sqlite3.OperationalError("disk I/O error")
        return original(actor, entity_name, payload)

    engine.create = flaky  # type: ignore[method-assign]
    rows = [
        {"code": "OK1", "name": "One", "country": "EG"},
        {"code": "BOOM", "name": "Two", "country": "EG"},
        {"code": "OK2", "name": "Three", "country": "DE"},
    ]
    result = porting.import_rows(engine, ACTOR, "shipper", rows)
    assert len(result["landed"]) == 2
    assert [item["code"] for item in result["quarantined"]] == ["database_error"]
