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
    searchable = [
        (entity, [item.name for item in entity.fields if item.kind in {"text", "enum", "ref"}])
        for entity in catalog.ENTITIES
    ]
    found = engine.store.search_all(searchable, pattern, limit)
    results: dict[str, Any] = {}
    total = 0
    for entity in catalog.ENTITIES:
        if entity.name not in found:
            continue
        hits, ids = found[entity.name]
        total += hits
        results[entity.name] = {
            "total": hits,
            "records": engine.store.find_in(entity, "id", ids),
            "truncated": hits > limit,
        }
    return {"query": query, "total": total, "results": results}
