"""Backup create/restore, authorised and audited.

Restore stages a copy, verifies integrity and schema version, then
atomically replaces the live database and hands the caller a live
connection back. Backup files are mode 0600.
"""

from __future__ import annotations

import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

from manifestline import catalog
from manifestline.engine import Engine, now_iso
from manifestline.errors import refuse
from manifestline.store import SCHEMA_VERSION, Store


def create_backup(engine: Engine, actor: str, destination: str | Path) -> Path:
    engine.authorize(actor, "backup")
    dest = Path(destination)
    if dest.exists():
        raise refuse("already_exists", f"backup already exists: {dest}")
    engine.store.conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    shutil.copyfile(engine.store.path, dest)
    if os.name == "posix":
        dest.chmod(0o600)
    with engine.store.transaction():
        engine.store.audit(
            actor, "backup.create", "database", str(dest), "backup created", now_iso()
        )
    return dest


def restore_backup(engine: Engine, actor: str, source: str | Path) -> Path:
    engine.authorize(actor, "backup")
    src = Path(source)
    if not src.exists():
        raise refuse("not_found", f"backup not found: {src}")
    live_path = engine.store.path
    fd, staging_name = tempfile.mkstemp(prefix="manifestline-restore-", dir=str(live_path.parent))
    os.close(fd)
    staging = Path(staging_name)
    try:
        shutil.copyfile(src, staging)
        probe = sqlite3.connect(str(staging))
        try:
            integrity = probe.execute("PRAGMA integrity_check").fetchone()
            if not integrity or integrity[0] != "ok":
                raise refuse("database_error", "backup failed integrity check")
            row = probe.execute(
                "SELECT value FROM schema_meta WHERE key = ?", ("version",)
            ).fetchone()
            if row is not None and int(row[0]) > SCHEMA_VERSION:
                raise refuse("schema_too_new", "backup schema is newer than supported")
        finally:
            probe.close()
        engine.store.conn.close()
        try:
            os.replace(staging, live_path)
        except OSError:
            engine.store.adopt(Store(live_path))
            raise
        for suffix in ("-wal", "-shm"):
            sidecar = Path(str(live_path) + suffix)
            if sidecar.exists():
                sidecar.unlink()
        if os.name == "posix":
            live_path.chmod(0o600)
        engine.store.adopt(Store(live_path))
        engine.store.initialise(catalog.ENTITIES)
        with engine.store.transaction():
            engine.store.audit(
                actor, "backup.restore", "database", str(src), "backup restored", now_iso()
            )
        return live_path
    finally:
        if staging.exists():
            staging.unlink()
