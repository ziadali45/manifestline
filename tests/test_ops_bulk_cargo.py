"""Diary, search and export outcomes for the bulk cargo commodity areas."""

import pytest

from commodity_rows import BULK_CARGO_ROWS
from conftest import diary_search_export
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(BULK_CARGO_ROWS))
def test_commodity_diary_search_export(engine: Engine, seed, entity: str) -> None:
    diary_search_export(engine, seed, entity, BULK_CARGO_ROWS[entity])
