"""Text rendering helpers. Formatting only; no derivations live here."""

from __future__ import annotations

import json
from typing import Any


def render_json(payload: Any) -> str:
    return json.dumps(payload, indent=2, sort_keys=True, default=str)


def render_record(record: dict[str, Any]) -> str:
    lines = []
    for key in sorted(record):
        value = record[key]
        lines.append(f"{key}: {'unknown' if value is None else value}")
    return "\n".join(lines)


def render_table(rows: list[dict[str, Any]], columns: list[str]) -> str:
    if not rows:
        return "(no records)"
    widths = {
        column: max(len(column), *(len(str(row.get(column, ""))) for row in rows))
        for column in columns
    }
    header = "  ".join(column.ljust(widths[column]) for column in columns)
    body = [
        "  ".join(str(row.get(column, "")).ljust(widths[column]) for column in columns)
        for row in rows
    ]
    return "\n".join([header, *body])
