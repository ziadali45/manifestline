"""Catalogue-wide outcomes: every entity, registry and workflow."""

import pytest

from conftest import ACTOR, make
from manifestline import catalog, checks, reports
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", catalog.ENTITIES, ids=lambda e: e.name)
def test_every_entity_creates(engine: Engine, entity: catalog.Entity) -> None:
    row = make(engine, entity.name)
    assert row["state"] == entity.initial_state
    for item in entity.fields:
        assert item.name in row


@pytest.mark.parametrize("area", catalog.AREAS)
def test_every_area_report(engine: Engine, area: str) -> None:
    payload = reports.run_report(engine, ACTOR, f"area-{area}")
    assert payload["area"] == area
    assert len(payload["entities"]) == 8


def test_registries_are_populated() -> None:
    assert len(reports.REGISTRY) >= 30
    assert len(checks.REGISTRY) >= 25
    assert len(catalog.ENTITIES) == 600
    assert len(catalog.AREAS) == 74


def test_all_refs_resolve() -> None:
    for entity in catalog.ENTITIES:
        for item in entity.fields:
            if item.kind == "ref":
                assert item.ref in catalog.BY_NAME
