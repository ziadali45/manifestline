"""Fruit reconciliation checks (banana through berry): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, packed_check_clean, packed_check_finding
from manifestline import checks_fruit
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "banana-packed-cartons-exceed-consignment",
        "banana_consignment",
        "packed",
        "carton_count",
        "banana_carton_packing_order",
        "carton packing orders sealed 11 banana cartons against 10 consigned",
    ),
    (
        "citrus-packed-cartons-exceed-consignment",
        "citrus_consignment",
        "waxed",
        "carton_count",
        "citrus_carton_packing_order",
        "carton packing orders sealed 11 citrus cartons against 10 consigned",
    ),
    (
        "avocado-packed-trays-exceed-consignment",
        "avocado_consignment",
        "graded",
        "tray_count",
        "avocado_tray_packing_order",
        "tray packing orders sealed 11 avocado trays against 10 consigned",
    ),
    (
        "mango-packed-cartons-exceed-consignment",
        "mango_consignment",
        "treated",
        "carton_count",
        "mango_carton_packing_order",
        "carton packing orders sealed 11 mango cartons against 10 consigned",
    ),
    (
        "pineapple-packed-cartons-exceed-consignment",
        "pineapple_consignment",
        "crowned",
        "carton_count",
        "pineapple_carton_packing_order",
        "carton packing orders sealed 11 pineapple cartons against 10 consigned",
    ),
    (
        "grape-packed-cartons-exceed-consignment",
        "grape_consignment",
        "cooled",
        "carton_count",
        "grape_carton_packing_order",
        "carton packing orders sealed 11 grape cartons against 10 consigned",
    ),
    (
        "berry-packed-punnets-exceed-consignment",
        "berry_consignment",
        "chilled",
        "punnet_count",
        "berry_punnet_packing_order",
        "punnet packing orders sealed 11 berry punnets against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_fruit.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_fruit.REGISTRY) == sorted(case[0] for case in CASES)
    assert len(CASES) == 7


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_packed_child_exceeds_declared(engine: Engine, seed, case) -> None:
    packed_check_finding(engine, seed, checks_fruit.REGISTRY, case)


@pytest.mark.parametrize("case", CASES[:3], ids=[case[0] for case in CASES[:3]])
def test_packed_child_within_declared_is_clean(engine: Engine, seed, case) -> None:
    packed_check_clean(engine, seed, checks_fruit.REGISTRY, case)


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert {name: _findings(engine, name) for name in checks_fruit.REGISTRY} == {
        name: [] for name in checks_fruit.REGISTRY
    }
