"""Diary: dated obligations derived from declared diary_date fields."""

from __future__ import annotations

from datetime import date
from typing import Any

from manifestline import catalog
from manifestline.engine import Engine


def diary(
    engine: Engine, actor: str, *, today: date, horizon_days: int = 30
) -> list[dict[str, Any]]:
    """Open records whose diary date falls within the horizon."""
    engine.authorize_read(actor)
    entries: list[dict[str, Any]] = []
    for entity in catalog.ENTITIES:
        if not entity.diary_date:
            continue
        for row in engine.store.rows_due(
            entity, entity.diary_date, _plus_days(today, horizon_days)
        ):
            if row["state"] in entity.terminal_states:
                continue
            entries.append(
                {
                    "entity": entity.name,
                    "id": row["id"],
                    "state": row["state"],
                    "due": row[entity.diary_date],
                    "overdue": str(row[entity.diary_date]) < today.isoformat(),
                }
            )
    entries.sort(key=lambda item: (str(item["due"]), str(item["entity"])))
    return entries


def _plus_days(today: date, days: int) -> str:
    from datetime import timedelta

    return (today + timedelta(days=days)).isoformat()


def diary_summary(engine: Engine, actor: str, *, today: date) -> dict[str, Any]:
    entries = diary(engine, actor, today=today)
    return {
        "total": len(entries),
        "overdue": sum(1 for entry in entries if entry["overdue"]),
        "by_entity": _count_by(entries, "entity"),
    }


def _count_by(entries: list[dict[str, Any]], key: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for entry in entries:
        counts[str(entry[key])] = counts.get(str(entry[key]), 0) + 1
    return counts
