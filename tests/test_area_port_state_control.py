"""Outcome tests for the port_state_control catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_port_state_control import (
    port_state_control_by_regime,
    port_state_control_detention_costs,
    port_state_control_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "port_state_inspection",
        "cleared>boarded",
        {
            "reference": "PSC-410",
            "regime": "paris_mou",
            "vessel_kind": "bulk_carrier",
            "inspector_count": 3,
            "freight_cents": 1240000,
            "inspected_on": "2027-08-03",
        },
    ),
    (
        "port_state_deficiency",
        "verified>notified",
        {
            "code": "PSD-17",
            "category": "machinery",
            "detainable": True,
            "item_count": 4,
            "rectification_cents": 96000,
            "found_on": "2027-08-03",
        },
    ),
    (
        "port_state_detention_order",
        "lifted>served",
        {
            "code": "PDO-12",
            "ground": "fire_safety",
            "berth_name": "North Quay berth 4",
            "detention_days": 6,
            "detention_cents": 315000,
            "issued_on": "2027-08-04",
        },
    ),
    (
        "port_state_rectification",
        "verified>in_progress",
        {
            "code": "PSR-29",
            "contractor_name": "Harbour Marine Repairs",
            "crew_count": 8,
            "parts_grams": 145000,
            "repair_cents": 482000,
            "completed_on": "2027-08-09",
        },
    ),
    (
        "port_state_reinspection",
        "passed>attended",
        {
            "code": "PRI-35",
            "scope": "detention_followup",
            "check_count": 27,
            "fee_cents": 74000,
            "reinspected_on": "2027-08-10",
        },
    ),
    (
        "port_state_appeal",
        "upheld>heard",
        {
            "code": "PSA-08",
            "appellant_name": "MV Aurora owners",
            "grounds": "technical",
            "hearing_count": 2,
            "legal_cents": 228000,
            "filed_on": "2027-08-06",
        },
    ),
    (
        "port_state_targeting_profile",
        "published>scored",
        {
            "code": "PST-44",
            "risk": "high",
            "targeting_score_bp": 8200,
            "prior_deficiency_count": 11,
            "assessment_cents": 35000,
            "assessed_on": "2027-08-02",
        },
    ),
    (
        "port_state_certificate_check",
        "accepted>checked",
        {
            "code": "PCC-21",
            "certificate_kind": "marpol",
            "page_count": 14,
            "certificate_valid": True,
            "check_cents": 42000,
            "checked_on": "2027-08-03",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_port_state_control_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_port_state_control_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "port_state_inspection",
        {
            "reference": "PSC-410-R1",
            "regime": "paris_mou",
            "vessel_kind": "bulk_carrier",
            "freight_cents": 1240000,
        },
        {
            "reference": "PSC-410-R2",
            "regime": "tokyo_mou",
            "vessel_kind": "bulk_carrier",
            "freight_cents": 860000,
        },
    )
    child = seed(
        "port_state_detention_order",
        port_state_inspection=pid,
        code="PDO-12-R1",
        ground="fire_safety",
        berth_name="North Quay berth 4",
        detention_days=6,
        detention_cents=315000,
    )
    engine.transition(ACTOR, "port_state_detention_order", child["id"], "served")
    engine.transition(ACTOR, "port_state_detention_order", child["id"], "lifted")
    seed(
        "port_state_rectification",
        port_state_inspection=pid,
        code="PSR-29-R1",
        contractor_name="Harbour Marine Repairs",
        repair_cents=482000,
    )
    assert port_state_control_pipeline(engine, ACTOR) == {
        "inspections_by_state": {"scheduled": 1, "cancelled": 1},
        "port_state_detention_order_by_ground": {"fire_safety": 1},
        "port_state_rectification_by_state": {"planned": 1},
    }
    assert port_state_control_by_regime(engine, ACTOR) == {
        "freight_cents_by_regime": {"paris_mou": 1240000},
        "freight_total_cents": 2100000,
        "freight_known": 2,
    }
    assert port_state_control_detention_costs(engine, ACTOR) == {
        "lifted_port_state_detention_order_totals": {
            "detention_cents": 315000,
            "detention_days": 6,
        },
        "repair_cents_by_state": {"planned": 482000},
    }
