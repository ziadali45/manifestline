"""Import round-trips for the secure cargo commodity areas."""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import import_round_trip
from manifestline.engine import Engine


@pytest.mark.parametrize("entity", sorted(SECURE_CARGO_ROWS))
def test_commodity_import_round_trip(engine: Engine, entity: str) -> None:
    import_round_trip(engine, entity, SECURE_CARGO_ROWS[entity])
