"""Injected configuration; domain code never reads the environment."""

from __future__ import annotations

import os
from collections.abc import Mapping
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
    vat_bp: int = 2000
    detention_free_days: int = 7
    actor: str | None = None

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
            vat_bp=_env_int(source, "MANIFESTLINE_VAT_BP", 2000, maximum=10000),
            detention_free_days=_env_int(source, "MANIFESTLINE_DETENTION_FREE_DAYS", 7),
            actor=(source.get("MANIFESTLINE_ACTOR") or "").strip() or None,
        )


def _env_int(
    source: Mapping[str, str], name: str, default: int, *, maximum: int | None = None
) -> int:
    raw = source.get(name)
    if raw is None or not raw.strip():
        return default
    try:
        value = int(raw.strip())
    except ValueError:
        raise refuse("bad_value", f"{name} must be an integer, got {raw!r}") from None
    if value < 0 or (maximum is not None and value > maximum):
        raise refuse("bad_value", f"{name} out of range: {value}")
    return value
