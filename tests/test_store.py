"""Store primitives: transactions, permissions, schema guard."""

import os
import sqlite3
import stat
from pathlib import Path

import pytest

from conftest import ACTOR, make_shipper, refuses
from manifestline import catalog
from manifestline.engine import Engine
from manifestline.store import Store


def test_database_permissions(tmp_path: Path) -> None:
    path = tmp_path / "perm.db"
    engine = Engine(Store(path))
    make_shipper(engine)
    engine.store.close()
    if os.name == "posix":
        assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_transaction_rolls_back(engine: Engine) -> None:
    with pytest.raises(RuntimeError), engine.store.transaction():
        make_shipper(engine, code="ROLLBACK")
        raise RuntimeError("boom")
    assert engine.list_rows(ACTOR, "shipper") == []


def test_nested_transaction_joins_outer(engine: Engine) -> None:
    with engine.store.transaction(), engine.store.transaction():
        make_shipper(engine, code="NESTED")
    assert len(engine.list_rows(ACTOR, "shipper")) == 1


def test_savepoint_rolls_back_one_row(engine: Engine) -> None:
    with engine.store.transaction():
        make_shipper(engine, code="KEEP")
        with pytest.raises(RuntimeError), engine.store.savepoint("sp1"):
            make_shipper(engine, code="DROP")
            raise RuntimeError("boom")
    codes = [row["code"] for row in engine.list_rows(ACTOR, "shipper")]
    assert codes == ["KEEP"]


def test_newer_schema_refused(tmp_path: Path) -> None:
    path = tmp_path / "future.db"
    conn = sqlite3.connect(str(path))
    conn.execute("CREATE TABLE schema_meta (key TEXT PRIMARY KEY, value TEXT)")
    conn.execute("INSERT INTO schema_meta VALUES ('version', '999')")
    conn.commit()
    conn.close()
    with refuses("schema_too_new"):
        Engine(Store(path))


def test_additive_migration_preserves_rows(tmp_path: Path) -> None:
    path = tmp_path / "legacy.db"
    conn = sqlite3.connect(str(path))
    conn.execute(
        "CREATE TABLE shipper (id TEXT PRIMARY KEY, state TEXT NOT NULL, "
        "created_at TEXT NOT NULL, updated_at TEXT NOT NULL, code TEXT, "
        "name TEXT, country TEXT)"
    )
    conn.execute(
        "INSERT INTO shipper VALUES ('shipper-000001', 'active', 't', 't', 'OLD', 'Old Co', 'EG')"
    )
    conn.commit()
    conn.close()
    engine = Engine(Store(path))
    row = engine.get(ACTOR, "shipper", "shipper-000001")
    assert row["code"] == "OLD"
    assert row["credit_limit_cents"] is None


def test_migrated_reference_column_keeps_foreign_key(tmp_path: Path) -> None:
    path = tmp_path / "legacy_ref.db"
    conn = sqlite3.connect(str(path))
    conn.execute(
        "CREATE TABLE charge (id TEXT PRIMARY KEY, state TEXT NOT NULL, "
        "created_at TEXT NOT NULL, updated_at TEXT NOT NULL, code TEXT)"
    )
    conn.commit()
    conn.close()
    engine = Engine(Store(path))
    fks = {
        (row[2], row[3], row[4])
        for row in engine.store.conn.execute("PRAGMA foreign_key_list(charge)")
    }
    assert ("shipment", "shipment", "id") in fks
    with pytest.raises(sqlite3.IntegrityError):
        engine.store.conn.execute(
            "INSERT INTO charge (id, state, created_at, updated_at, shipment) "
            "VALUES ('charge-x', 'draft', 't', 't', 'shipment-missing')"
        )


def test_integrity_and_counts(engine: Engine) -> None:
    assert engine.store.integrity_ok()
    assert engine.store.count(catalog.entity("shipper")) == 0
    make_shipper(engine)
    assert engine.store.count(catalog.entity("shipper")) == 1


def test_reference_fields_are_indexed(engine: Engine) -> None:
    names = {
        row[0]
        for row in engine.store.conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'index'"
        )
    }
    assert "idx_charge_shipment" in names
    assert "idx_shipment_shipper" in names
    assert "idx_invoice_client_account" in names


def test_reopen_skips_ddl_when_catalogue_unchanged(tmp_path: Path) -> None:
    path = tmp_path / "fingerprinted.db"
    engine = Engine(Store(path))
    make_shipper(engine, code="KEEP")
    engine.store.close()
    reopened = Store(path)
    statements: list[str] = []
    reopened.conn.set_trace_callback(statements.append)
    Engine(reopened)
    reopened.conn.set_trace_callback(None)
    assert not [sql for sql in statements if "CREATE TABLE" in sql and "schema_meta" not in sql]
    assert Engine(reopened).list_rows(ACTOR, "shipper")[0]["code"] == "KEEP"


def test_catalogue_change_reruns_additive_ddl(tmp_path: Path) -> None:
    path = tmp_path / "changed.db"
    engine = Engine(Store(path))
    engine.store.conn.execute("DROP TABLE charge")
    engine.store.conn.execute(
        "UPDATE schema_meta SET value = 'stale' WHERE key = 'catalogue_fingerprint'"
    )
    engine.store.close()
    reopened = Engine(Store(path))
    tables = {
        row[0]
        for row in reopened.store.conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        )
    }
    assert "charge" in tables


def test_initialise_recreates_dropped_table(tmp_path: Path) -> None:
    path = tmp_path / "dropped.db"
    engine = Engine(Store(path))
    make_shipper(engine)
    engine.store.conn.execute("DROP TABLE shipper")
    engine.store.conn.commit()
    engine.store.close()
    reopened = Engine(Store(path))
    assert reopened.list_rows(ACTOR, "shipper") == []
    reopened.store.close()
