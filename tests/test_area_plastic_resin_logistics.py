"""Outcome tests for the plastic_resin_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_plastic_resin_logistics import (
    plastic_resin_logistics_bagging_costs,
    plastic_resin_logistics_by_polymer_kind,
    plastic_resin_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "resin_consignment",
        "delivered>packed",
        {
            "reference": "PR-660",
            "polymer_kind": "polyethylene",
            "form": "pellets",
            "load_grams": 19500000000,
            "freight_cents": 2745000,
            "ship_on": "2027-12-02",
        },
    ),
    (
        "resin_silo_storage",
        "emptied>filling",
        {
            "code": "RSS-42",
            "silo_name": "Resin silo 9",
            "stored_grams": 9000000000,
            "contamination_bp": 15,
            "storage_cents": 231000,
            "stored_on": "2027-12-05",
        },
    ),
    (
        "resin_melt_flow_test",
        "certified>tested",
        {
            "code": "RMT-57",
            "method": "melt_index",
            "viscosity_bp": 1240,
            "sample_count": 10,
            "test_cents": 89000,
            "tested_on": "2027-11-29",
        },
    ),
    (
        "resin_bagging_run",
        "completed>running",
        {
            "code": "RBR-24",
            "bag_count": 390000,
            "bag_weight_grams": 25000,
            "film_thickness_mm": 120,
            "bagging_cents": 655000,
            "bagged_on": "2027-12-01",
        },
    ),
    (
        "resin_contamination_check",
        "passed>inspected",
        {
            "code": "RCC-76",
            "inspector_name": "J. Lindqvist",
            "foreign_particle_count": 4,
            "contamination_bp": 18,
            "check_cents": 97000,
            "checked_on": "2027-11-30",
        },
    ),
    (
        "resin_recycled_content_claim",
        "verified>evidenced",
        {
            "code": "RRC-31",
            "claim_kind": "post_consumer",
            "recycled_bp": 3500,
            "evidence_count": 14,
            "claim_cents": 76000,
            "claimed_on": "2027-11-28",
        },
    ),
    (
        "resin_tanker_wash",
        "certified>washing",
        {
            "code": "RTW-68",
            "tanker_tag": "Tanker TK-214",
            "wash_water_grams": 28000000,
            "residue_bp": 3,
            "food_grade": True,
            "wash_cents": 118000,
            "washed_on": "2027-12-01",
        },
    ),
    (
        "resin_converter_delivery",
        "invoiced>routed",
        {
            "code": "RCD-93",
            "converter_name": "Northgate moulding works",
            "delivered_grams": 2600000000,
            "pallet_count": 104,
            "delivery_cents": 143000,
            "delivered_on": "2027-12-09",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_plastic_resin_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_plastic_resin_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "resin_consignment",
        {
            "reference": "PR-660-R1",
            "polymer_kind": "polyethylene",
            "form": "pellets",
            "freight_cents": 2745000,
        },
        {
            "reference": "PR-660-R2",
            "polymer_kind": "polypropylene",
            "form": "pellets",
            "freight_cents": 1690000,
        },
    )
    child = seed(
        "resin_bagging_run",
        resin_consignment=pid,
        code="RBR-24-R1",
        bag_count=390000,
        bagging_cents=655000,
    )
    engine.transition(ACTOR, "resin_bagging_run", child["id"], "running")
    engine.transition(ACTOR, "resin_bagging_run", child["id"], "completed")
    seed(
        "resin_contamination_check",
        resin_consignment=pid,
        code="RCC-76-R1",
        inspector_name="J. Lindqvist",
        check_cents=97000,
    )
    seed(
        "resin_recycled_content_claim",
        resin_consignment=pid,
        code="RRC-31-R1",
        claim_kind="post_consumer",
    )
    assert plastic_resin_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "resin_recycled_content_claim_by_claim_kind": {"post_consumer": 1},
        "resin_contamination_check_by_state": {"scheduled": 1},
    }
    assert plastic_resin_logistics_by_polymer_kind(engine, ACTOR) == {
        "freight_cents_by_polymer_kind": {"polyethylene": 2745000},
        "freight_total_cents": 4435000,
        "freight_known": 2,
    }
    assert plastic_resin_logistics_bagging_costs(engine, ACTOR) == {
        "completed_resin_bagging_run_totals": {"bagging_cents": 655000, "bag_count": 390000},
        "check_cents_by_state": {"scheduled": 97000},
    }
