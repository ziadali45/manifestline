"""Secure cargo reconciliation checks (vaccine through watch and jewellery): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, child_walker, seed_walk
from manifestline import checks_secure_cargo
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "vaccine-packed-shippers-exceed-consignment",
        "vaccine_consignment",
        "packed",
        "shipper_count",
        "vaccine_shipper_packing_order",
        "packing orders sealed 11 shippers against 10 consigned",
    ),
    (
        "blood-product-packed-coolers-exceed-consignment",
        "blood_product_consignment",
        "packed",
        "cooler_count",
        "blood_product_cooler_packing_order",
        "packing orders sealed 11 coolers against 10 consigned",
    ),
    (
        "organ-transport-packed-cases-exceed-consignment",
        "organ_transport_consignment",
        "packed",
        "case_count",
        "organ_transport_case_packing_order",
        "packing orders sealed 11 cases against 10 consigned",
    ),
    (
        "currency-shipment-packed-cassettes-exceed-consignment",
        "currency_shipment_consignment",
        "counted",
        "cassette_count",
        "currency_shipment_cassette_packing_order",
        "packing orders sealed 11 cassettes against 10 consigned",
    ),
    (
        "bullion-packed-crates-exceed-consignment",
        "bullion_consignment",
        "assayed",
        "crate_count",
        "bullion_crate_packing_order",
        "packing orders sealed 11 crates against 10 consigned",
    ),
    (
        "gemstone-packed-parcels-exceed-consignment",
        "gemstone_consignment",
        "sorted",
        "parcel_count",
        "gemstone_parcel_packing_order",
        "packing orders sealed 11 parcels against 10 consigned",
    ),
    (
        "watch-jewellery-packed-boxes-exceed-consignment",
        "watch_jewellery_consignment",
        "inspected",
        "box_count",
        "watch_jewellery_box_packing_order",
        "packing orders sealed 11 boxes against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_secure_cargo.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_secure_cargo.REGISTRY) == sorted(case[0] for case in CASES)
    assert len(CASES) == 7


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_packed_child_exceeds_declared(engine: Engine, seed, case) -> None:
    name, parent_entity, parent_state, field, child_entity, detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="SEC-1", **{field: 10}
    )
    walk = child_walker(engine, seed, parent_entity, parent["id"])
    walk(child_entity, "despatched", **{field: 11})
    walk(child_entity, "requested", **{field: 99})
    assert _findings(engine, name) == [
        {"check": name, "entity": parent_entity, "id": parent["id"], "detail": detail}
    ]


@pytest.mark.parametrize("case", CASES[:3], ids=[case[0] for case in CASES[:3]])
def test_packed_child_within_declared_is_clean(engine: Engine, seed, case) -> None:
    name, parent_entity, parent_state, field, child_entity, _detail = case
    parent = seed_walk(
        engine, seed, parent_entity, (parent_state,), reference="SEC-2", **{field: 10}
    )
    child_walker(engine, seed, parent_entity, parent["id"])(
        child_entity, "despatched", **{field: 10}
    )
    assert _findings(engine, name) == []


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert {name: _findings(engine, name) for name in checks_secure_cargo.REGISTRY} == {
        name: [] for name in checks_secure_cargo.REGISTRY
    }
