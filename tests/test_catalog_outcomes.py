"""Catalogue-wide outcomes: every entity, registry and workflow."""

from datetime import date

import pytest

from conftest import ACTOR, EXPECTED_AREAS, EXPECTED_ENTITIES, make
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
    payload = reports.run_report(engine, ACTOR, f"area-{area}", today=date(2027, 1, 15))
    assert payload["area"] == area
    assert len(payload["entities"]) == 8


def test_registries_are_populated() -> None:
    assert len(reports.REGISTRY) >= 30
    assert len(checks.REGISTRY) >= 25
    assert len(catalog.ENTITIES) == EXPECTED_ENTITIES
    assert len(catalog.AREAS) == EXPECTED_AREAS


def test_all_refs_resolve() -> None:
    for entity in catalog.ENTITIES:
        for item in entity.fields:
            if item.kind == "ref":
                assert item.ref in catalog.BY_NAME


def test_list_page_bounds_in_sql(engine, seed) -> None:
    for index in range(5):
        seed("barge_voyage", reference=f"BV-P{index}", waterway="Rhine")
    total, page = engine.list_page(ACTOR, "barge_voyage", {}, limit=2)
    assert total == 5
    assert [row["reference"] for row in page] == ["BV-P0", "BV-P1"]
    total, page = engine.list_page("operator", "barge_voyage", {"state": "planned"}, limit=None)
    assert total == 5 and len(page) == 5
