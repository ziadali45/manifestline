"""Import round-trips for the grains commodity areas."""

import pytest

from commodity_rows import GRAINS_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(GRAINS_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, GRAINS_ROWS[entity])
