"""Shared check finding shape, one home for every check module."""

from __future__ import annotations

from typing import Any


def finding(check: str, entity: str, record_id: Any, detail: str) -> dict[str, Any]:
    return {"check": check, "entity": entity, "id": record_id, "detail": detail}
