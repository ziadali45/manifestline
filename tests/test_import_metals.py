"""Import round-trips for the metals commodity areas."""

import pytest

from commodity_rows import METALS_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(METALS_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, METALS_ROWS[entity])
