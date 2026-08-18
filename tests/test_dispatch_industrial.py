"""Position dispatch outcomes for the industrial commodity areas."""

import pytest

from commodity_rows import INDUSTRIAL_ROWS
from conftest import position_dispatch
from manifestline import services_industrial
from manifestline.engine import Engine

CASES = (
    ("chip_consignment", services_industrial.chip_consignment_position),
    (
        "turbine_component_consignment",
        services_industrial.turbine_component_consignment_position,
    ),
    ("rolling_stock_consignment", services_industrial.rolling_stock_consignment_position),
    ("ship_engine_consignment", services_industrial.ship_engine_consignment_position),
    (
        "power_transformer_consignment",
        services_industrial.power_transformer_consignment_position,
    ),
    ("data_centre_consignment", services_industrial.data_centre_consignment_position),
    (
        "medical_imaging_consignment",
        services_industrial.medical_imaging_consignment_position,
    ),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, INDUSTRIAL_ROWS[entity])
