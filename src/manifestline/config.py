"""Injected configuration; domain code never reads the environment."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from manifestline.errors import refuse

LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


@dataclass(frozen=True)
class Config:
    db_path: Path = Path("manifestline.db")
    log_level: str = "INFO"
    sentry_dsn: str | None = None
    import_max_bytes: int = 10 * 1024 * 1024

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> Config:
        source = os.environ if env is None else env
        level = source.get("MANIFESTLINE_LOG_LEVEL", "INFO").upper()
        if level not in LOG_LEVELS:
            raise refuse("bad_value", f"MANIFESTLINE_LOG_LEVEL must be one of {LOG_LEVELS}")
        dsn = source.get("MANIFESTLINE_SENTRY_DSN") or None
        return cls(
            db_path=Path(source.get("MANIFESTLINE_DB", "manifestline.db")),
            log_level=level,
            sentry_dsn=dsn,
        )
