"""Position dispatch outcomes for the metals commodity areas."""

import pytest

from commodity_rows import METALS_ROWS
from conftest import position_dispatch
from manifestline import services_metals
from manifestline.engine import Engine

CASES = (
    ("zinc_concentrate_consignment", services_metals.zinc_concentrate_consignment_position),
    ("lead_concentrate_consignment", services_metals.lead_concentrate_consignment_position),
    ("tin_concentrate_consignment", services_metals.tin_concentrate_consignment_position),
    ("cobalt_consignment", services_metals.cobalt_consignment_position),
    ("tungsten_consignment", services_metals.tungsten_consignment_position),
    ("molybdenum_consignment", services_metals.molybdenum_consignment_position),
    ("vanadium_consignment", services_metals.vanadium_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, METALS_ROWS[entity])
