"""Outcome tests for the cotton_trade catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_cotton_trade import (
    cotton_trade_by_staple_class,
    cotton_trade_lot_costs,
    cotton_trade_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "cotton_contract",
        "delivered>allocated",
        {
            "reference": "COT-415",
            "staple_class": "long",
            "origin_region": "west_africa",
            "bale_count": 480,
            "freight_cents": 1325000,
            "ship_on": "2027-09-06",
        },
    ),
    (
        "cotton_bale_lot",
        "shipped>classed",
        {
            "code": "CBL-22",
            "grade": "strict_middling",
            "gin_name": "Riverbend gin",
            "bale_count": 120,
            "lot_weight_grams": 261000000,
            "moisture_bp": 780,
            "lot_cents": 358000,
            "baled_on": "2027-09-02",
        },
    ),
    (
        "cotton_fibre_test",
        "certified>analysed",
        {
            "code": "CFT-47",
            "instrument": "hvi",
            "strength_bp": 3150,
            "sample_count": 8,
            "test_cents": 49000,
            "tested_on": "2027-09-03",
        },
    ),
    (
        "cotton_gin_run",
        "completed>ginning",
        {
            "code": "CGR-31",
            "gin_stand_count": 6,
            "seed_cotton_grams": 840000000,
            "lint_turnout_bp": 3850,
            "ginning_cents": 196000,
            "run_on": "2027-09-01",
        },
    ),
    (
        "cotton_warehouse_receipt",
        "released>received",
        {
            "code": "CWR-56",
            "warehouse_name": "Delta cotton warehouse",
            "bale_count": 240,
            "receipt_weight_grams": 522000000,
            "fire_watch": True,
            "storage_cents": 112000,
            "received_on": "2027-09-04",
        },
    ),
    (
        "cotton_export_licence",
        "issued>reviewed",
        {
            "code": "CEL-18",
            "destination_country": "Vietnam",
            "quota_grams": 1044000000,
            "duty_bp": 250,
            "licence_cents": 38000,
            "issued_on": "2027-09-05",
        },
    ),
    (
        "cotton_phytosanitary_certificate",
        "certified>treated",
        {
            "code": "CPC-64",
            "pest_risk": "low",
            "bale_count": 120,
            "fumigant_grams": 9600,
            "certificate_cents": 27000,
            "inspected_on": "2027-09-03",
        },
    ),
    (
        "cotton_price_fixation",
        "settled>fixed",
        {
            "code": "CPF-39",
            "exchange": "ice",
            "basis_cents": 1450,
            "contract_count": 12,
            "fixation_cents": 61000,
            "fixed_on": "2027-08-30",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_cotton_trade_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_cotton_trade_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "cotton_contract",
        {
            "reference": "COT-415-R1",
            "staple_class": "long",
            "origin_region": "west_africa",
            "freight_cents": 1325000,
        },
        {
            "reference": "COT-415-R2",
            "staple_class": "medium",
            "origin_region": "west_africa",
            "freight_cents": 684000,
        },
    )
    child = seed(
        "cotton_bale_lot",
        cotton_contract=pid,
        code="CBL-22-R1",
        grade="strict_middling",
        gin_name="Riverbend gin",
        bale_count=120,
        lot_cents=358000,
    )
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "classed")
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "compressed")
    engine.transition(ACTOR, "cotton_bale_lot", child["id"], "shipped")
    seed(
        "cotton_fibre_test",
        cotton_contract=pid,
        code="CFT-47-R1",
        instrument="hvi",
        test_cents=49000,
    )
    assert cotton_trade_pipeline(engine, ACTOR) == {
        "contracts_by_state": {"agreed": 1, "cancelled": 1},
        "cotton_bale_lot_by_grade": {"strict_middling": 1},
        "cotton_fibre_test_by_state": {"sampled": 1},
    }
    assert cotton_trade_by_staple_class(engine, ACTOR) == {
        "freight_cents_by_staple_class": {"long": 1325000},
        "freight_total_cents": 2009000,
        "freight_known": 2,
    }
    assert cotton_trade_lot_costs(engine, ACTOR) == {
        "shipped_cotton_bale_lot_totals": {"lot_cents": 358000, "bale_count": 120},
        "test_cents_by_state": {"sampled": 49000},
    }
