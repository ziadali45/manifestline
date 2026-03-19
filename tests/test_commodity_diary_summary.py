"""Diary summary and search limits over commodity consignments."""

from __future__ import annotations

from datetime import date

import pytest

from conftest import ACTOR
from manifestline import diary, search
from manifestline.engine import Engine
from manifestline.errors import DomainError


def test_diary_summary_counts_commodity_due_dates(engine: Engine, seed) -> None:
    seed(
        "tea_consignment",
        reference="TEA-DIARY-1",
        leaf_kind="assam",
        pack_kind="chest",
        chest_count=120,
        freight_cents=240000,
        ship_on="2030-02-01",
    )
    seed(
        "zinc_concentrate_consignment",
        reference="ZNC-DIARY-1",
        concentrate_kind="sphalerite",
        destination_kind="smelter",
        bag_count=900,
        freight_cents=610000,
        ship_on="2030-01-20",
    )
    summary = diary.diary_summary(engine, ACTOR, today=date(2030, 1, 25))
    assert summary["total"] >= 2
    assert summary["overdue"] >= 1
    assert summary["by_entity"]["tea_consignment"] == 1
    assert summary["by_entity"]["zinc_concentrate_consignment"] == 1


def test_search_limit_and_blank_query(engine: Engine, seed) -> None:
    seed(
        "slate_consignment",
        reference="SLT-LIMIT-1",
        slate_kind="roofing",
        finish_kind="honed",
        crate_count=44,
        freight_cents=98000,
        ship_on="2030-03-03",
    )
    found = search.search(engine, ACTOR, "SLT-LIMIT", limit=1)
    assert found["total"] == 1
    assert found["results"]["slate_consignment"]["truncated"] is False
    with pytest.raises(DomainError) as blank:
        search.search(engine, ACTOR, "   ")
    assert blank.value.code == "bad_value"
    with pytest.raises(DomainError) as limit:
        search.search(engine, ACTOR, "SLT", limit=0)
    assert limit.value.code == "bad_value"
