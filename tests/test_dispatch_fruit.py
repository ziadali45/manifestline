"""Position dispatch outcomes for the fruit commodity areas."""

import pytest

from commodity_rows import FRUIT_ROWS
from conftest import position_dispatch
from manifestline import services_fruit
from manifestline.engine import Engine

CASES = (
    ("banana_consignment", services_fruit.banana_consignment_position),
    ("citrus_consignment", services_fruit.citrus_consignment_position),
    ("avocado_consignment", services_fruit.avocado_consignment_position),
    ("mango_consignment", services_fruit.mango_consignment_position),
    ("pineapple_consignment", services_fruit.pineapple_consignment_position),
    ("grape_consignment", services_fruit.grape_consignment_position),
    ("berry_consignment", services_fruit.berry_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, FRUIT_ROWS[entity])
