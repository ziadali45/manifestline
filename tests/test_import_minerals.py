"""Import round-trips for the minerals commodity areas."""

import pytest

from commodity_rows import MINERALS_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(MINERALS_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, MINERALS_ROWS[entity])
