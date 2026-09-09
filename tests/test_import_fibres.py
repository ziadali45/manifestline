"""Import round-trips for the fibres commodity areas."""

import pytest

from commodity_rows import FIBRES_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(FIBRES_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, FIBRES_ROWS[entity])
