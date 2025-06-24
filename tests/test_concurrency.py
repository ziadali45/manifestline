"""Multi-writer behaviour: two connections, one database file.

Writers serialise on BEGIN IMMEDIATE; a second writer waits for the
first transaction instead of failing or interleaving rows, and unique
constraints still refuse duplicates created by the other connection.
"""

from __future__ import annotations

import sqlite3
import threading
from pathlib import Path

import pytest

from conftest import ACTOR, make_shipper, refuses
from manifestline.engine import Engine
from manifestline.store import Store


def test_second_writer_waits_for_first_transaction(tmp_path: Path) -> None:
    path = tmp_path / "shared.db"
    first = Engine(Store(path))
    make_shipper(first, code="SEED")
    done = threading.Event()
    errors: list[BaseException] = []

    def write_second() -> None:
        # A connection belongs to its creating thread; the second
        # writer opens its own, as a separate process would.
        second = Engine(Store(path))
        try:
            make_shipper(second, code="SECOND")
        except BaseException as exc:  # surfaced by assertion below
            errors.append(exc)
        finally:
            second.store.close()
            done.set()

    with first.store.transaction():
        make_shipper(first, code="FIRST")
        worker = threading.Thread(target=write_second)
        worker.start()
        # The second writer cannot complete while the first holds the
        # write lock; it must wait, not error or slip a row in.
        assert not done.wait(timeout=0.5)
    worker.join(timeout=10)
    assert done.is_set()
    assert errors == []
    codes = sorted(row["code"] for row in first.list_rows(ACTOR, "shipper"))
    assert codes == ["FIRST", "SECOND", "SEED"]
    first.store.close()


def test_unique_refusal_across_connections(tmp_path: Path) -> None:
    path = tmp_path / "unique.db"
    first = Engine(Store(path))
    make_shipper(first, code="DUP")
    second = Engine(Store(path))
    with refuses("unique_violation"):
        make_shipper(second, code="DUP")
    assert len(second.list_rows(ACTOR, "shipper")) == 1
    first.store.close()
    second.store.close()


def test_reader_sees_only_committed_rows(tmp_path: Path) -> None:
    path = tmp_path / "reader.db"
    writer = Engine(Store(path))
    make_shipper(writer, code="COMMITTED")
    reader = Engine(Store(path))
    with writer.store.transaction():
        make_shipper(writer, code="UNCOMMITTED")
        codes = [row["code"] for row in reader.list_rows(ACTOR, "shipper")]
        assert codes == ["COMMITTED"]
    codes = sorted(row["code"] for row in reader.list_rows(ACTOR, "shipper"))
    assert codes == ["COMMITTED", "UNCOMMITTED"]
    writer.store.close()
    reader.store.close()


def test_locked_database_surfaces_sqlite_error(tmp_path: Path) -> None:
    path = tmp_path / "locked.db"
    first = Engine(Store(path))
    make_shipper(first, code="SEED")
    second = Engine(Store(path))
    second.store.conn.execute("PRAGMA busy_timeout = 100")
    with first.store.transaction(), pytest.raises(sqlite3.OperationalError):
        make_shipper(second, code="BLOCKED")
    first.store.close()
    second.store.close()
