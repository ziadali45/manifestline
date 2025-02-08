"""Outcome tests for the seafood_cold_chain catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_seafood_cold_chain import (
    seafood_cold_chain_by_species,
    seafood_cold_chain_pipeline,
    seafood_cold_chain_temperature_check_costs,
)

BEHAVIOUR_CASES = (
    (
        "seafood_consignment",
        "delivered>chilled",
        {
            "reference": "SEA-540",
            "species": "salmon",
            "product_form": "fillet",
            "crate_count": 420,
            "freight_cents": 1920000,
            "ship_on": "2027-11-18",
        },
    ),
    (
        "seafood_temperature_check",
        "passed>probed",
        {
            "code": "STC-33",
            "probe_kind": "core",
            "sample_count": 36,
            "excursion_bp": 90,
            "check_cents": 44000,
            "checked_on": "2027-11-17",
        },
    ),
    (
        "seafood_ice_supply",
        "reconciled>crushed",
        {
            "code": "SIS-21",
            "ice_kind": "flake",
            "bag_count": 180,
            "ice_grams": 4500000,
            "melt_bp": 1200,
            "supply_cents": 51000,
            "loaded_on": "2027-11-18",
        },
    ),
    (
        "seafood_grading_run",
        "packed>sorted",
        {
            "code": "SGR-49",
            "grade": "premium",
            "fish_count": 1250,
            "downgrade_bp": 260,
            "grading_cents": 88000,
            "graded_on": "2027-11-17",
        },
    ),
    (
        "seafood_live_tank",
        "shipped>filled",
        {
            "code": "SLT-15",
            "tank_count": 4,
            "water_grams": 2400000,
            "oxygen_bp": 8800,
            "tank_cents": 67000,
            "stocked_on": "2027-11-18",
        },
    ),
    (
        "seafood_traceability_label",
        "scanned>printed",
        {
            "code": "STL-72",
            "catch_area": "North Sea catch area",
            "label_count": 420,
            "scan_count": 398,
            "label_cents": 19000,
            "printed_on": "2027-11-18",
        },
    ),
    (
        "seafood_market_delivery",
        "invoiced>routed",
        {
            "code": "SMD-88",
            "market_name": "Billingsgate wholesale market",
            "delivered_crates": 420,
            "shortfall_count": 3,
            "delivery_cents": 98000,
            "delivered_on": "2027-11-19",
        },
    ),
    (
        "seafood_hygiene_audit",
        "passed>audited",
        {
            "code": "SHA-27",
            "audit_kind": "haccp",
            "finding_count": 2,
            "score_bp": 9400,
            "audit_cents": 73000,
            "audited_on": "2027-11-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_seafood_cold_chain_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_seafood_cold_chain_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "seafood_consignment",
        {
            "reference": "SEA-540-R1",
            "species": "salmon",
            "product_form": "fillet",
            "freight_cents": 1920000,
        },
        {
            "reference": "SEA-540-R2",
            "species": "cod",
            "product_form": "whole",
            "freight_cents": 684000,
        },
    )
    child = seed(
        "seafood_temperature_check",
        seafood_consignment=pid,
        code="STC-33-R1",
        probe_kind="core",
        sample_count=36,
        check_cents=44000,
    )
    engine.transition(ACTOR, "seafood_temperature_check", child["id"], "probed")
    engine.transition(ACTOR, "seafood_temperature_check", child["id"], "passed")
    seed(
        "seafood_hygiene_audit",
        seafood_consignment=pid,
        code="SHA-27-R1",
        audit_kind="haccp",
        audit_cents=73000,
    )
    assert seafood_cold_chain_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "seafood_temperature_check_by_probe_kind": {"core": 1},
        "seafood_hygiene_audit_by_state": {"scheduled": 1},
    }
    assert seafood_cold_chain_by_species(engine, ACTOR) == {
        "freight_cents_by_species": {"salmon": 1920000},
        "freight_total_cents": 2604000,
        "freight_known": 2,
    }
    assert seafood_cold_chain_temperature_check_costs(engine, ACTOR) == {
        "passed_seafood_temperature_check_totals": {"check_cents": 44000, "sample_count": 36},
        "audit_cents_by_state": {"scheduled": 73000},
    }
