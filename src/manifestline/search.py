"""Cross-catalogue text search over declared text/enum/ref fields.

Search is read-seat authorised and bounded: at most ``limit`` hits
per entity, with the total reported so truncation is never silent.
LIKE wildcards in the query are escaped.
"""

from __future__ import annotations

from typing import Any

from manifestline import catalog
from manifestline.engine import Engine
from manifestline.errors import refuse


def _escape_like(text: str) -> str:
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def search(engine: Engine, actor: str, query: str, *, limit: int = 20) -> dict[str, Any]:
    engine.authorize_read(actor)
    if not query.strip():
        raise refuse("bad_value", "search query must be non-blank")
    if limit <= 0:
        raise refuse("bad_value", "limit must be positive")
    pattern = f"%{_escape_like(query.strip())}%"
    results: dict[str, Any] = {}
    total = 0
    for entity in catalog.ENTITIES:
        text_fields = [item.name for item in entity.fields if item.kind in {"text", "enum", "ref"}]
        if not text_fields:
            continue
        clauses = " OR ".join(f"{name} LIKE ? ESCAPE '\\'" for name in text_fields)
        rows = engine.store.conn.execute(
            f"SELECT * FROM {entity.name} WHERE {clauses} ORDER BY id",
            [pattern] * len(text_fields),
        ).fetchall()
        if rows:
            total += len(rows)
            results[entity.name] = {
                "total": len(rows),
                "records": [dict(row) for row in rows[:limit]],
                "truncated": len(rows) > limit,
            }
    return {"query": query, "total": total, "results": results}
