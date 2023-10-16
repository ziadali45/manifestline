"""Shared CLI scenario helpers for the marine end-to-end tests."""

from __future__ import annotations

import json
from typing import Any

import pytest

from conftest import cli_create_args
from manifestline.cli import main

Capsys = pytest.CaptureFixture[str]


def run(db: str, *args: str) -> int:
    return main(["--db", db, *args])


def _json(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().out)


def _error(capsys: Capsys) -> Any:
    return json.loads(capsys.readouterr().err)


def _create(db: str, capsys: Capsys, entity: str, **fields: str) -> dict[str, Any]:
    assert run(db, "--json", *cli_create_args(entity, **fields)) == 0, entity
    return _json(capsys)


def _seed(db: str, capsys: Capsys, entity: str, spec: str) -> dict[str, Any]:
    """Create from a pipe-separated field=value spec (values may hold spaces)."""
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    return _create(db, capsys, entity, **fields)


def _get(db: str, capsys: Capsys, entity: str, record_id: str) -> Any:
    assert run(db, "--json", "entity", "get", entity, record_id) == 0
    return _json(capsys)


def _move(db: str, capsys: Capsys, entity: str, record_id: str, *targets: str) -> None:
    for target in targets:
        assert run(db, "--json", "entity", "transition", entity, record_id, target) == 0
        assert _json(capsys)["state"] == target


def _position(db: str, capsys: Capsys, name: str, record_id: str) -> Any:
    assert run(db, "--json", "service", name, record_id) == 0, name
    return _json(capsys)


def _analytics(db: str, capsys: Capsys, name: str) -> Any:
    assert run(db, "--json", "analytics", name) == 0, name
    return _json(capsys)


def _reports(db: str, capsys: Capsys, expected: dict[str, Any]) -> None:
    for name, payload in expected.items():
        assert run(db, "report", "run", name) == 0, name
        assert _json(capsys) == payload, name


def _calc(db: str, capsys: Capsys, name: str, params: str, expected: int) -> None:
    sets = [item for pair in params.split() for item in ("--set", pair)]
    assert run(db, "--json", "calc", "run", name, *sets) == 0, name
    assert _json(capsys) == {"calculator": name, "result": expected}, name


def _lifecycle_fields(
    db: str,
    capsys: Capsys,
    entity: str,
    fields: dict[str, str],
    target: str,
    checks: dict[str, Any],
    reports: dict[str, Any],
) -> None:
    """Create, check exact fields, transition, get, list and run reports."""
    row = _create(db, capsys, entity, **fields)
    assert row["id"] == f"{entity}-000001"
    assert {key: row[key] for key in checks} == checks
    _move(db, capsys, entity, row["id"], target)
    fetched = _get(db, capsys, entity, row["id"])
    assert (fetched["reference"], fetched["state"]) == (fields["reference"], target)
    assert run(db, "--json", "entity", "list", entity, "--state", target) == 0
    listed = _json(capsys)
    assert listed["total"] == 1
    assert [item["reference"] for item in listed["records"]] == [fields["reference"]]
    _reports(db, capsys, reports)


def _lifecycle(
    db: str,
    capsys: Capsys,
    entity: str,
    spec: str,
    target: str,
    checks: dict[str, Any],
    reports: dict[str, Any],
) -> None:
    """Spec-string variant of the lifecycle scenario."""
    fields = dict(pair.split("=", 1) for pair in spec.split("|"))
    _lifecycle_fields(db, capsys, entity, fields, target, checks, reports)
