"""Import/export with jsonschema data contracts and quarantine.

Import runs in one transaction with a savepoint per row: a bad row is
quarantined with a typed reason, good rows land, and the caller gets a
partial answer (never a silent success). Export is scoped by the read
seat through the engine.
"""

from __future__ import annotations

import json
import sqlite3
from typing import Any

import jsonschema

from manifestline import catalog
from manifestline.declarations import Entity
from manifestline.engine import Engine
from manifestline.errors import DomainError, refuse

_KIND_SCHEMA: dict[str, dict[str, Any]] = {
    "text": {"type": "string", "minLength": 1},
    "date": {"type": "string", "format": "date"},
    "ref": {"type": "string", "minLength": 1},
    "enum": {"type": "string"},
    "cents": {"type": "integer"},
    "count": {"type": "integer", "minimum": 0},
    "bp": {"type": "integer", "minimum": 0},
    "grams": {"type": "integer", "minimum": 0},
    "mm": {"type": "integer", "minimum": 0},
    "bool": {"type": "boolean"},
}


def entity_schema(entity: Entity) -> dict[str, Any]:
    properties: dict[str, Any] = {}
    required: list[str] = []
    for item in entity.fields:
        schema = dict(_KIND_SCHEMA[item.kind])
        if item.kind == "enum":
            schema["enum"] = list(item.choices)
        if item.minimum is not None and item.kind in {"cents", "count", "bp", "grams", "mm"}:
            schema["minimum"] = item.minimum
        properties[item.name] = schema
        if item.required:
            required.append(item.name)
    return {
        "type": "object",
        "properties": properties,
        "required": required,
        "additionalProperties": False,
    }


def export_entity(engine: Engine, actor: str, entity_name: str) -> dict[str, Any]:
    rows = engine.all_rows(actor, entity_name)
    return {"entity": entity_name, "records": rows}


def import_rows(
    engine: Engine, actor: str, entity_name: str, rows: list[dict[str, Any]]
) -> dict[str, Any]:
    """Import rows; returns landed ids and quarantined row reasons."""
    entity = catalog.entity(entity_name)
    schema = entity_schema(entity)
    validator = jsonschema.Draft202012Validator(schema)
    landed: list[str] = []
    quarantined: list[dict[str, Any]] = []
    with engine.store.transaction():
        for index, row in enumerate(rows):
            if not isinstance(row, dict):
                quarantined.append(
                    {"index": index, "code": "schema_violation", "detail": "row is not an object"}
                )
                continue
            errors = sorted(validator.iter_errors(row), key=lambda e: list(e.path))
            if errors:
                quarantined.append(
                    {
                        "index": index,
                        "code": "schema_violation",
                        "detail": "; ".join(error.message for error in errors),
                    }
                )
                continue
            try:
                with engine.store.savepoint(f"import_row_{index}"):
                    created = engine.create(actor, entity_name, row)
            except DomainError as exc:
                quarantined.append({"index": index, "code": exc.code, "detail": exc.message})
            except sqlite3.Error as exc:
                # A raw database failure quarantines its row like any
                # other refusal; it must not abort the whole import.
                quarantined.append({"index": index, "code": "database_error", "detail": str(exc)})
            else:
                landed.append(str(created["id"]))
    return {"entity": entity_name, "landed": landed, "quarantined": quarantined}


def parse_import_text(text: str, *, max_bytes: int) -> list[dict[str, Any]]:
    if len(text.encode("utf-8")) > max_bytes:
        raise refuse("too_large", f"import exceeds {max_bytes} bytes")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise refuse("bad_value", f"import is not valid JSON: {exc}") from exc
    records = data.get("records") if isinstance(data, dict) else data
    if not isinstance(records, list):
        raise refuse("bad_value", "import must be a list or an object with records")
    return records
