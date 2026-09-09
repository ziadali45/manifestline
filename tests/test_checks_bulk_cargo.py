"""Bulk cargo reconciliation checks (bauxite through ethanol): seeded findings."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from conftest import ACTOR, packed_check_clean, packed_check_finding
from manifestline import checks_bulk_cargo
from manifestline.engine import Engine

TODAY = date(2027, 6, 1)

# (check, parent, parent_state, count_field, child, expected_detail)
CASES = [
    (
        "bauxite-loaded-barges-exceed-consignment",
        "bauxite_consignment",
        "washed",
        "barge_count",
        "bauxite_barge_loading_order",
        "barge loading orders trimmed 11 barges against 10 consigned",
    ),
    (
        "alumina-bagged-bags-exceed-consignment",
        "alumina_consignment",
        "bagged",
        "bag_count",
        "alumina_bagging_order",
        "bagging orders sealed 11 alumina bags against 10 consigned",
    ),
    (
        "urea-palletised-pallets-exceed-consignment",
        "urea_consignment",
        "conditioned",
        "pallet_count",
        "urea_palletising_order",
        "palletising orders wrapped 11 urea pallets against 10 consigned",
    ),
    (
        "sulphur-loaded-hoppers-exceed-consignment",
        "sulphur_consignment",
        "formed",
        "hopper_count",
        "sulphur_hopper_loading_order",
        "hopper loading orders sealed 11 sulphur hoppers against 10 consigned",
    ),
    (
        "bitumen-filled-drums-exceed-consignment",
        "bitumen_consignment",
        "heated",
        "drum_count",
        "bitumen_drum_filling_order",
        "drum filling orders sealed 11 bitumen drums against 10 consigned",
    ),
    (
        "ethanol-loaded-tanks-exceed-consignment",
        "ethanol_consignment",
        "denatured",
        "tank_count",
        "ethanol_tank_loading_order",
        "tank loading orders sealed 11 ethanol tanks against 10 consigned",
    ),
]


def _findings(engine: Engine, name: str) -> list[dict[str, Any]]:
    return checks_bulk_cargo.REGISTRY[name](engine, ACTOR, TODAY)


def test_registry_names() -> None:
    assert sorted(checks_bulk_cargo.REGISTRY) == sorted(case[0] for case in CASES)
    assert len(CASES) == 6


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_packed_child_exceeds_declared(engine: Engine, seed, case) -> None:
    packed_check_finding(engine, seed, checks_bulk_cargo.REGISTRY, case)


@pytest.mark.parametrize("case", CASES[:3], ids=[case[0] for case in CASES[:3]])
def test_packed_child_within_declared_is_clean(engine: Engine, seed, case) -> None:
    packed_check_clean(engine, seed, checks_bulk_cargo.REGISTRY, case)


def test_checks_empty_when_clean(engine: Engine, seed) -> None:
    assert {name: _findings(engine, name) for name in checks_bulk_cargo.REGISTRY} == {
        name: [] for name in checks_bulk_cargo.REGISTRY
    }
