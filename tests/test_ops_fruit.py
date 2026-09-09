"""Diary, search and export outcomes for the fruit commodity areas."""

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import diary_search_export
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(FRUIT_ROWS))
def test_commodity_diary_search_export(engine: Engine, seed, entity: str) -> None:
    diary_search_export(engine, seed, entity, FRUIT_ROWS[entity])
