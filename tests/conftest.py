"""Shared fixtures and seed helpers, imported by every test module."""

from __future__ import annotations

import itertools
import os
import re
import shutil
from collections import deque
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import date, timedelta
from functools import partial
from pathlib import Path
from typing import Any

import pytest

from manifestline import catalog, diary, porting, search
from manifestline.engine import Engine
from manifestline.store import Store

ACTOR = "operator"
os.environ.setdefault("MANIFESTLINE_ACTOR", ACTOR)
# Pinned catalogue size: bumped in the same commit as a new area.
EXPECTED_ENTITIES = 1848
EXPECTED_AREAS = 231
_counter = itertools.count(1)


@pytest.fixture(scope="session")
def _template_db(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """One fully-initialised empty database, copied per test.

    Creating every declared table per test dominates suite time; the
    catalogue fingerprint makes reopening a copy O(1), so each test
    still gets an isolated database file.
    """
    path = tmp_path_factory.mktemp("template") / "template.db"
    Engine(Store(path)).store.close()
    return path


@pytest.fixture()
def engine(tmp_path: Path, _template_db: Path) -> Iterator[Engine]:
    path = tmp_path / "test.db"
    shutil.copyfile(_template_db, path)
    eng = Engine(Store(path))
    yield eng
    eng.store.close()
    shutil.rmtree(tmp_path, ignore_errors=True)


def unique_token() -> str:
    return f"T{next(_counter):05d}"


def payload_for(engine: Engine, entity_name: str, **overrides: Any) -> dict[str, Any]:
    """Build a valid payload, creating referenced records recursively."""
    entity = catalog.entity(entity_name)
    payload: dict[str, Any] = {}
    for item in entity.fields:
        if item.name in overrides:
            continue
        if not item.required:
            continue
        if item.kind == "ref":
            payload[item.name] = make(engine, str(item.ref))["id"]
        elif item.kind == "enum":
            payload[item.name] = item.choices[0]
        elif item.kind == "date":
            payload[item.name] = "2027-01-15"
        elif item.kind in {"cents", "count", "bp", "grams", "mm"}:
            payload[item.name] = 100
        elif item.kind == "bool":
            payload[item.name] = True
        elif item.name in {"code", "reference", "number", "email"}:
            token = unique_token()
            payload[item.name] = f"{token.lower()}@example.com" if item.name == "email" else token
        elif item.name == "role":
            payload[item.name] = "operator"
        else:
            payload[item.name] = f"{item.name} value"
    payload.update(overrides)
    return payload


def make(engine: Engine, entity_name: str, **overrides: Any) -> dict[str, Any]:
    if entity_name == "staff_member" and not engine.list_rows(ACTOR, "staff_member"):
        overrides.setdefault("code", ACTOR)
        overrides.setdefault("role", "admin")
    return engine.create(ACTOR, entity_name, payload_for(engine, entity_name, **overrides))


def make_shipper(engine: Engine, **overrides: Any) -> dict[str, Any]:
    defaults: dict[str, Any] = {
        "code": unique_token(),
        "name": "Acme Exports",
        "country": "EG",
    }
    defaults.update(overrides)
    return engine.create(ACTOR, "shipper", defaults)


def make_consignee(engine: Engine, **overrides: Any) -> dict[str, Any]:
    defaults: dict[str, Any] = {
        "code": unique_token(),
        "name": "Buyer GmbH",
        "country": "DE",
    }
    defaults.update(overrides)
    return engine.create(ACTOR, "consignee", defaults)


def make_shipment(engine: Engine, **overrides: Any) -> dict[str, Any]:
    shipper = make_shipper(engine)
    consignee = make_consignee(engine)
    defaults: dict[str, Any] = {
        "reference": unique_token(),
        "shipper": shipper["id"],
        "consignee": consignee["id"],
        "mode": "sea",
        "origin": "EGALY",
        "destination": "DEHAM",
    }
    defaults.update(overrides)
    return engine.create(ACTOR, "shipment", defaults)


def make_invoice(engine: Engine, *, total_cents: int = 240_000) -> dict[str, Any]:
    shipper = make_shipper(engine)
    account = engine.create(
        ACTOR,
        "client_account",
        {
            "code": unique_token(),
            "shipper": shipper["id"],
            "currency": "USD",
            "credit_limit_cents": 1_000_000,
        },
    )
    invoice = engine.create(
        ACTOR,
        "invoice",
        {
            "number": unique_token(),
            "client_account": account["id"],
            "due_on": "2027-02-01",
        },
    )
    engine.create(
        ACTOR,
        "invoice_line",
        {
            "invoice": invoice["id"],
            "description": "Freight",
            "amount_cents": total_cents,
        },
    )
    return invoice


def assert_lifecycle(engine: Engine, entity_name: str) -> None:
    """Create, fetch, list and transition one record; assert each outcome."""
    from manifestline import catalog as _catalog

    entity = _catalog.entity(entity_name)
    row = make(engine, entity_name)
    assert row["state"] == entity.initial_state
    assert row["id"].startswith(f"{entity_name}-")
    fetched = engine.get(ACTOR, entity_name, row["id"])
    assert fetched["id"] == row["id"]
    listed = engine.list_rows(ACTOR, entity_name)
    assert row["id"] in {item["id"] for item in listed}
    by_state = engine.group_count(ACTOR, entity_name, "state")
    assert by_state[entity.initial_state] >= 1
    if entity.transitions:
        target = entity.transitions[0][1]
        moved = engine.transition(ACTOR, entity_name, row["id"], target)
        assert moved["state"] == target


def assert_requires_fields(engine: Engine, entity_name: str) -> None:
    import pytest

    from manifestline.errors import DomainError

    with pytest.raises(DomainError):
        engine.create(ACTOR, entity_name, {})


@contextmanager
def refuses(code: str | None = None) -> Iterator[None]:
    """Assert a DomainError, optionally with exactly this stable code."""
    import pytest

    from manifestline.errors import DomainError

    with pytest.raises(DomainError) as caught:
        yield
    if code is not None:
        assert caught.value.code == code


def cli_create_args(entity_name: str, **fields: str) -> tuple[str, ...]:
    """Argv for `entity create` with --set pairs, shared by CLI tests."""
    args: list[str] = ["entity", "create", entity_name]
    for name, value in fields.items():
        args += ["--set", f"{name}={value}"]
    return tuple(args)


SHIPPER_ARGS = cli_create_args("shipper", code="ACME", name="Acme", country="EG")
CONSIGNEE_ARGS = cli_create_args("consignee", code="BUY", name="Buyer", country="DE")


def shipment_args(**extra: str) -> tuple[str, ...]:
    """Argv for the shared Alexandria-to-Hamburg sea shipment seed."""
    fields = {
        "reference": "S-1",
        "shipper": "shipper-000001",
        "consignee": "consignee-000001",
        "mode": "sea",
        "origin": "EGALY",
        "destination": "DEHAM",
    }
    fields.update(extra)
    return cli_create_args("shipment", **fields)


@pytest.fixture()
def seed(engine: Engine):
    """make() bound to the test engine, for seeding report rows."""
    return partial(make, engine)


def guide_behaviour_cases(area: str) -> tuple[tuple[str, str, dict[str, Any]], ...]:
    """Behaviour cases derived from the area's executed guide section.

    The guide creates every record with distinct values; reusing those
    values here keeps one source of truth instead of a copied table
    per area. The move pair is an illegal target then a legal one,
    both read from the declared transition graph.
    """
    guide = (Path(__file__).parent.parent / "docs" / "guide.md").read_text()
    section = re.search(rf"^## \d+\. .*\({area}\)\n(.*?)(?=^## \d+\.|\Z)", guide, re.M | re.S)
    assert section is not None, area
    cases = []
    for line in section.group(1).splitlines():
        match = re.match(r"manifestline --db demo\.db entity create (\w+) (.*)", line)
        if not match:
            continue
        entity_name, rest = match.groups()
        fields: dict[str, Any] = {}
        for name, raw in re.findall(r'--set (\w+)=("[^"]+"|\S+)', rest):
            value = raw.strip('"')
            kind = catalog.entity(entity_name).field(name).kind
            if kind == "ref":
                continue
            if kind == "cents":
                fields[name] = round(float(value) * 100)
            elif kind == "bool":
                fields[name] = value.lower() in ("true", "yes", "1")
            elif kind in ("count", "grams", "mm", "bp"):
                fields[name] = int(value)
            else:
                fields[name] = value
        entity = catalog.entity(entity_name)
        direct = [b for a, b in entity.transitions if a == entity.states[0]]
        invalid = next(
            state
            for state in reversed(entity.states)
            if state not in direct and state != entity.states[0]
        )
        cases.append((entity_name, f"{invalid}>{direct[0]}", fields))
    assert len(cases) == 8, area
    return tuple(cases)


def area_cases(cases):
    """Parametrize an area behaviour test over its BEHAVIOUR_CASES table."""
    return pytest.mark.parametrize(
        ("entity", "moves", "overrides"),
        cases,
        ids=[case[0] for case in cases],
    )


@pytest.fixture()
def behaviour(engine: Engine):
    """assert_behaviour bound to the test engine."""
    return partial(assert_behaviour, engine)


def assert_behaviour(
    engine: Engine, entity_name: str, transitions: str, **overrides: Any
) -> dict[str, Any]:
    """Distinct-value behaviour: fields, refused moves, unique, valid move.

    ``transitions`` is ``invalid>valid``; the duplicate check runs when the
    overrides carry a unique field (code/reference/number/email).
    """
    invalid, _, valid = transitions.partition(">")
    duplicate = bool({"code", "reference", "number", "email"} & overrides.keys())
    import pytest

    from manifestline.errors import DomainError

    row = make(engine, entity_name, **overrides)
    entity = catalog.entity(entity_name)
    assert row["state"] == entity.initial_state
    for name, value in overrides.items():
        assert row[name] == value, f"{entity_name}.{name}"
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity_name, row["id"], invalid)
    assert caught.value.code == "invalid_transition"
    if duplicate:
        with pytest.raises(DomainError) as dup:
            make(engine, entity_name, **overrides)
        assert dup.value.code == "unique_violation"
    moved = engine.transition(ACTOR, entity_name, row["id"], valid)
    assert moved["state"] == valid
    assert engine.get(ACTOR, entity_name, row["id"])["state"] == valid
    return row


def child_walker(engine: Engine, seed: Any, parent: str, pid: str) -> Any:
    """Return a seeder that walks a child record to a target state."""

    def walk(entity: str, target: str, **fields: Any) -> dict:
        row = seed(entity, **{parent: pid}, **fields)
        declared = catalog.entity(entity)
        routes = {declared.states[0]: ()}
        queue = deque([declared.states[0]])
        while queue:
            state = queue.popleft()
            for source, nxt in declared.transitions:
                if source == state and nxt not in routes:
                    routes[nxt] = routes[state] + (nxt,)
                    queue.append(nxt)
        for state in routes[target]:
            engine.transition(ACTOR, entity, row["id"], state)
        return row

    return walk


def seed_walk(
    engine: Engine, seed: Any, entity: str, states: tuple[str, ...] = (), **fields: Any
) -> dict:
    """Seed one row and walk it through ``states``."""
    row = seed(entity, **fields)
    for state in states:
        engine.transition(ACTOR, entity, row["id"], state)
    return row


def seed_pair(
    engine: Engine,
    seed: Any,
    entity: str,
    parent_fields: dict[str, Any],
    cancelled_fields: dict[str, Any],
) -> str:
    """Seed a live parent plus its cancelled counterpart; return parent id."""
    parent = seed(entity, **parent_fields)
    cancelled = seed(entity, **cancelled_fields)
    engine.transition(ACTOR, entity, cancelled["id"], "cancelled")
    return str(parent["id"])


def packed_check_finding(engine: Engine, seed: Any, registry: Any, case: Any) -> None:
    """Seed an over-packed consignment and assert the exact finding."""
    name, parent_entity, parent_state, field, child_entity, detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="COM-1", **{field: 10}
    )
    walk = child_walker(engine, seed, parent_entity, parent["id"])
    walk(child_entity, "despatched", **{field: 11})
    walk(child_entity, "requested", **{field: 99})
    assert registry[name](engine, ACTOR, date(2027, 6, 1)) == [
        {"check": name, "entity": parent_entity, "id": parent["id"], "detail": detail}
    ]


def packed_check_clean(engine: Engine, seed: Any, registry: Any, case: Any) -> None:
    """Seed an exactly-packed consignment and assert no finding."""
    name, parent_entity, parent_state, field, child_entity, _detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="COM-2", **{field: 10}
    )
    child_walker(engine, seed, parent_entity, parent["id"])(
        child_entity, "despatched", **{field: 10}
    )
    assert registry[name](engine, ACTOR, date(2027, 6, 1)) == []


def assayed_health_case(
    engine: Engine, seed: Any, pair: Any, walker: Any, rows: Any, case: Any
) -> None:
    """Seed one consignment pair with assays, a done lot and a declaration.

    The expected health dict is built from the shared row and the case
    table, so each area keeps its exact values in one tuple instead of
    a copied seeding script.
    """
    health, parent, kind2, assay, lot, declaration = case
    row = rows[parent]
    kind_field = next(name for name in row if name.endswith("_kind"))
    count_field = next(name for name in row if name.endswith("_count"))
    live = {name: value for name, value in row.items() if name != "ship_on"}
    cancelled = dict(
        live,
        reference=row["reference"] + "-H2",
        freight_cents=row["freight_cents"] // 2,
        **{kind_field: kind2},
    )
    pid = pair(parent, live, cancelled)
    walk = walker(parent, pid)
    for state in ("passed", "passed", "passed", "failed"):
        walk(assay, state)
    lot_entity, lot_state, measure, measure_value, group_field, group_value = lot
    walk(lot_entity, lot_state, **{measure: measure_value, group_field: group_value})
    decl_entity, decl_code, decl_field, decl_value = declaration
    seed(decl_entity, **{parent: pid, "code": decl_code, decl_field: decl_value})
    initial = catalog.entity(parent).states[0]
    noun = parent.rsplit("_", 1)[-1] + "s"
    done_key = f"{lot_state}_{measure}"
    assert health(engine, ACTOR) == {
        f"{noun}_by_state": {initial: 1, "cancelled": 1},
        f"{noun}_by_{kind_field}": {row[kind_field]: 1, kind2: 1},
        count_field: row[count_field],
        "freight_cents": row["freight_cents"],
        f"{assay}_by_state": {"passed": 3, "failed": 1},
        f"{assay}_pass_bp": 7500,
        done_key: measure_value,
        f"{done_key}_by_{group_field}": {group_value: measure_value},
        f"{decl_entity}_by_{decl_field}": {decl_value: 1},
    }


def commodity_reports_case(engine: Engine, seed: Any, rows: Any, case: Any) -> None:
    """Seed a consignment pair, lot and assay; assert the three reports.

    Expected pipeline, by-kind and lot-cost dicts are built from the
    shared row and case table, keeping each area's exact values in
    one tuple.
    """
    (pipeline, by_kind, costs), parent, kind2, lot, assay, assay_cents_key = case
    row = rows[parent]
    kind_field = next(name for name in row if name.endswith("_kind"))
    live = {name: row[name] for name in ("reference", kind_field, "freight_cents")}
    pack_field = next((name for name in row if name.endswith("_kind") and name != kind_field), None)
    if pack_field is not None:
        live[pack_field] = row[pack_field]
    cancelled = dict(
        live,
        reference=row["reference"] + "-R2",
        freight_cents=row["freight_cents"] // 2,
        **{kind_field: kind2},
    )
    live["reference"] = row["reference"] + "-R1"
    pid = seed_pair(engine, seed, parent, live, cancelled)
    lot_entity, lot_fields, lot_transitions = lot
    child = seed(lot_entity, **{parent: pid}, **lot_fields)
    for state in lot_transitions:
        engine.transition(ACTOR, lot_entity, child["id"], state)
    assay_entity, assay_fields = assay
    seed(assay_entity, **{parent: pid}, **assay_fields)
    group_field = next(name for name in lot_fields if name.endswith("_name"))
    initial = catalog.entity(parent).states[0]
    assay_initial = catalog.entity(assay_entity).states[0]
    noun = parent.rsplit("_", 1)[-1] + "s"
    assert pipeline(engine, ACTOR) == {
        f"{noun}_by_state": {initial: 1, "cancelled": 1},
        f"{lot_entity}_by_{group_field}": {lot_fields[group_field]: 1},
        f"{assay_entity}_by_state": {assay_initial: 1},
    }
    assert by_kind(engine, ACTOR) == {
        f"freight_cents_by_{kind_field}": {row[kind_field]: row["freight_cents"]},
        "freight_total_cents": row["freight_cents"] + row["freight_cents"] // 2,
        "freight_known": 2,
    }
    cents_field = next(name for name in lot_fields if name.endswith("_cents"))
    count_field = next(name for name in lot_fields if name.endswith("_count"))
    assay_cents = next(value for name, value in assay_fields.items() if name.endswith("_cents"))
    assert costs(engine, ACTOR) == {
        f"{lot_transitions[-1]}_{lot_entity}_totals": {
            cents_field: lot_fields[cents_field],
            count_field: lot_fields[count_field],
        },
        assay_cents_key: {assay_initial: assay_cents},
    }


@pytest.fixture()
def pair(engine: Engine, seed: Any):
    """seed_pair bound to the test engine and seeder."""
    return partial(seed_pair, engine, seed)


@pytest.fixture()
def walker(engine: Engine, seed: Any):
    """child_walker bound to the test engine and seeder."""
    return partial(child_walker, engine, seed)


def import_round_trip(engine: Engine, entity: str, row: dict[str, Any]) -> None:
    """One good row lands, a malformed twin quarantines, re-import refuses."""
    bad = {**row, "reference": f"{row['reference']}-BAD", "freight_cents": "not-a-number"}
    result = porting.import_rows(engine, ACTOR, entity, [row, bad])
    assert len(result["landed"]) == 1
    assert len(result["quarantined"]) == 1
    rows = engine.all_rows(ACTOR, entity)
    assert rows[0]["reference"] == row["reference"]
    assert rows[0]["freight_cents"] == row["freight_cents"]
    again = porting.import_rows(engine, ACTOR, entity, [row])
    assert again["landed"] == []
    assert len(again["quarantined"]) == 1


def position_dispatch(
    engine: Engine, seed: Any, service: Any, entity: str, row: dict[str, Any]
) -> None:
    """A freshly seeded consignment dispatches to its position service."""
    seeded = seed(entity, **row)
    payload = service(engine, ACTOR, seeded["id"])
    assert payload["reference"] == row["reference"]
    assert payload["failed_tests"] == 0
    assert payload["test_pass_bp"] is None


def diary_search_export(engine: Engine, seed: Any, entity: str, row: dict[str, Any]) -> None:
    """The seeded consignment is due in the diary, findable and exportable."""
    seeded = seed(entity, **row)
    entries = diary.diary(
        engine,
        ACTOR,
        today=date.fromisoformat(str(row["ship_on"])) - timedelta(days=10),
        horizon_days=30,
    )
    assert any(entry["entity"] == entity and entry["id"] == seeded["id"] for entry in entries)
    found = search.search(engine, ACTOR, str(row["reference"]))
    assert found["total"] == 1
    assert found["results"][entity]["records"][0]["reference"] == row["reference"]
    exported = porting.export_entity(engine, ACTOR, entity)
    assert exported["entity"] == entity
    assert exported["records"][0]["reference"] == row["reference"]
    assert exported["records"][0]["freight_cents"] == row["freight_cents"]
