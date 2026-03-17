"""Position dispatch outcomes for the grains commodity areas."""

import pytest

from commodity_rows import GRAINS_ROWS
from conftest import position_dispatch
from manifestline import services_grains
from manifestline.engine import Engine

CASES = (
    ("quinoa_consignment", services_grains.quinoa_consignment_position),
    ("lentil_consignment", services_grains.lentil_consignment_position),
    ("chickpea_consignment", services_grains.chickpea_consignment_position),
    ("soybean_consignment", services_grains.soybean_consignment_position),
    ("maize_export_shipment", services_grains.maize_export_shipment_position),
    ("sorghum_consignment", services_grains.sorghum_consignment_position),
    ("millet_consignment", services_grains.millet_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, GRAINS_ROWS[entity])
