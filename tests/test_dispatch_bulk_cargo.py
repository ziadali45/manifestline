"""Position dispatch outcomes for the bulk cargo commodity areas."""

import pytest

from commodity_rows import BULK_CARGO_ROWS
from conftest import position_dispatch
from manifestline import services_bulk_cargo
from manifestline.engine import Engine

CASES = (
    ("bauxite_consignment", services_bulk_cargo.bauxite_consignment_position),
    ("alumina_consignment", services_bulk_cargo.alumina_consignment_position),
    ("urea_consignment", services_bulk_cargo.urea_consignment_position),
    ("sulphur_consignment", services_bulk_cargo.sulphur_consignment_position),
    ("bitumen_consignment", services_bulk_cargo.bitumen_consignment_position),
    ("ethanol_consignment", services_bulk_cargo.ethanol_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, BULK_CARGO_ROWS[entity])
