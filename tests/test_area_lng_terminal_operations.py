"""Outcome tests for the lng_terminal_operations catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_lng_terminal_operations import (
    lng_terminal_operations_by_trade_kind,
    lng_terminal_operations_pipeline,
    lng_terminal_operations_sendout_costs,
)

BEHAVIOUR_CASES = (
    (
        "lng_cargo",
        "regasified>berthed",
        {
            "reference": "LNG-880",
            "trade_kind": "term",
            "operation": "import",
            "parcel_grams": 62000000000,
            "freight_cents": 4850000,
            "arrival_on": "2027-08-09",
        },
    ),
    (
        "lng_storage_tank",
        "holding>filling",
        {
            "code": "LST-11",
            "tank_kind": "full_containment",
            "capacity_grams": 80000000000,
            "heel_bp": 420,
            "storage_cents": 612000,
            "gauged_on": "2027-08-10",
        },
    ),
    (
        "lng_regasification_run",
        "completed>vaporising",
        {
            "code": "LRG-19",
            "vaporiser_kind": "open_rack",
            "sendout_grams": 54000000000,
            "vaporiser_count": 6,
            "regasification_cents": 438000,
            "run_on": "2027-08-14",
        },
    ),
    (
        "lng_loading_arm_inspection",
        "passed>inspected",
        {
            "code": "LAI-24",
            "arm_kind": "liquid",
            "seal_count": 8,
            "defect_count": 1,
            "inspection_cents": 83000,
            "inspected_on": "2027-08-08",
        },
    ),
    (
        "lng_boiloff_gas_record",
        "closed>captured",
        {
            "code": "LBG-37",
            "disposition": "reliquefied",
            "boiloff_grams": 310000000,
            "recovery_bp": 9650,
            "handling_cents": 126000,
            "recorded_on": "2027-08-12",
        },
    ),
    (
        "lng_truck_loading",
        "dispatched>loading",
        {
            "code": "LTL-45",
            "haulier_name": "ColdRoute Tankers",
            "loaded_grams": 19000000,
            "truck_count": 1,
            "loading_cents": 54000,
            "loaded_on": "2027-08-13",
        },
    ),
    (
        "lng_gas_quality_test",
        "certified>analysed",
        {
            "code": "LGQ-52",
            "sample_kind": "cargo",
            "methane_bp": 9240,
            "sample_count": 5,
            "test_cents": 61000,
            "tested_on": "2027-08-10",
        },
    ),
    (
        "lng_berth_compatibility",
        "approved>assessed",
        {
            "code": "LBC-68",
            "vessel_name": "MV Aurora Gas",
            "manifold_mm": 406,
            "mooring_count": 14,
            "assessment_cents": 92000,
            "assessed_on": "2027-08-04",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_lng_terminal_operations_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_lng_terminal_operations_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "lng_cargo",
        {
            "reference": "LNG-880-R1",
            "trade_kind": "term",
            "operation": "import",
            "freight_cents": 4850000,
        },
        {
            "reference": "LNG-880-R2",
            "trade_kind": "spot",
            "operation": "import",
            "freight_cents": 1975000,
        },
    )
    child = seed(
        "lng_regasification_run",
        lng_cargo=pid,
        code="LRG-19-R1",
        vaporiser_kind="open_rack",
        sendout_grams=54000000000,
        regasification_cents=438000,
    )
    engine.transition(ACTOR, "lng_regasification_run", child["id"], "vaporising")
    engine.transition(ACTOR, "lng_regasification_run", child["id"], "sendout")
    engine.transition(ACTOR, "lng_regasification_run", child["id"], "completed")
    seed(
        "lng_gas_quality_test",
        lng_cargo=pid,
        code="LGQ-52-R1",
        sample_kind="cargo",
        test_cents=61000,
    )
    assert lng_terminal_operations_pipeline(engine, ACTOR) == {
        "cargoes_by_state": {"nominated": 1, "cancelled": 1},
        "lng_regasification_run_by_vaporiser_kind": {"open_rack": 1},
        "lng_gas_quality_test_by_state": {"sampled": 1},
    }
    assert lng_terminal_operations_by_trade_kind(engine, ACTOR) == {
        "freight_cents_by_trade_kind": {"term": 4850000},
        "freight_total_cents": 6825000,
        "freight_known": 2,
    }
    assert lng_terminal_operations_sendout_costs(engine, ACTOR) == {
        "completed_lng_regasification_run_totals": {
            "sendout_grams": 54000000000,
            "regasification_cents": 438000,
        },
        "test_cents_by_state": {"sampled": 61000},
    }
