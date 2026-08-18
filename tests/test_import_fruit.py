"""Import round-trips for the fruit commodity areas."""

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(FRUIT_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, FRUIT_ROWS[entity])
