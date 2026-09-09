"""Position dispatch outcomes for the secure cargo commodity areas."""

import pytest

from commodity_rows import SECURE_CARGO_ROWS
from conftest import position_dispatch
from manifestline import services_secure_cargo
from manifestline.engine import Engine

CASES = (
    ("vaccine_consignment", services_secure_cargo.vaccine_consignment_position),
    ("blood_product_consignment", services_secure_cargo.blood_product_consignment_position),
    ("organ_transport_consignment", services_secure_cargo.organ_transport_consignment_position),
    (
        "currency_shipment_consignment",
        services_secure_cargo.currency_shipment_consignment_position,
    ),
    ("bullion_consignment", services_secure_cargo.bullion_consignment_position),
    ("gemstone_consignment", services_secure_cargo.gemstone_consignment_position),
    ("watch_jewellery_consignment", services_secure_cargo.watch_jewellery_consignment_position),
)


@pytest.mark.parametrize("entity,service", CASES)
def test_commodity_position_dispatch(engine: Engine, seed, entity: str, service) -> None:
    position_dispatch(engine, seed, service, entity, SECURE_CARGO_ROWS[entity])
