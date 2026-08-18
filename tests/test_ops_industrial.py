"""Diary, search and export outcomes for the industrial commodity areas."""

import pytest

from commodity_rows import INDUSTRIAL_ROWS
from conftest import diary_search_export
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(INDUSTRIAL_ROWS))
def test_commodity_diary_search_export(engine: Engine, seed, entity: str) -> None:
    diary_search_export(engine, seed, entity, INDUSTRIAL_ROWS[entity])
