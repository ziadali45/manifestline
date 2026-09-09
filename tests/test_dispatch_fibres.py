"""Position dispatch outcomes for the fibres commodity areas."""

import pytest

from commodity_rows import FIBRES_ROWS
from conftest import position_dispatch
from manifestline import services_fibres
from manifestline.engine import Engine

CASES = (
    ("tea_consignment", services_fibres.tea_consignment_position),
    ("sesame_consignment", services_fibres.sesame_consignment_position),
    ("flax_consignment", services_fibres.flax_consignment_position),
    ("hemp_consignment", services_fibres.hemp_consignment_position),
    ("sisal_consignment", services_fibres.sisal_consignment_position),
    ("coir_consignment", services_fibres.coir_consignment_position),
    ("ramie_consignment", services_fibres.ramie_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, FIBRES_ROWS[entity])
