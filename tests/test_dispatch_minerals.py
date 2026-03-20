"""Position dispatch outcomes for the minerals commodity areas."""

import pytest

from commodity_rows import MINERALS_ROWS
from conftest import position_dispatch
from manifestline import services_minerals
from manifestline.engine import Engine

CASES = (
    ("slate_consignment", services_minerals.slate_consignment_position),
    ("limestone_consignment", services_minerals.limestone_consignment_position),
    ("silica_sand_consignment", services_minerals.silica_sand_consignment_position),
    ("feldspar_consignment", services_minerals.feldspar_consignment_position),
    ("kaolin_consignment", services_minerals.kaolin_consignment_position),
    ("bentonite_consignment", services_minerals.bentonite_consignment_position),
    ("perlite_consignment", services_minerals.perlite_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, MINERALS_ROWS[entity])
