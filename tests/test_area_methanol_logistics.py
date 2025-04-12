"""Outcome tests for the methanol_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_methanol_logistics import (
    methanol_logistics_by_grade_kind,
    methanol_logistics_pipeline,
    methanol_logistics_shore_tank_lot_costs,
)

BEHAVIOUR_CASES = (
    (
        "methanol_consignment",
        "discharged>loaded",
        {
            "reference": "MTH-481",
            "grade_kind": "aa_grade",
            "carriage_kind": "chemical_tanker",
            "tank_count": 6,
            "freight_cents": 4825000,
            "load_on": "2028-11-14",
        },
    ),
    (
        "methanol_shore_tank_lot",
        "loaded>received",
        {
            "code": "MSTL-31",
            "terminal_name": "North jetty tank farm",
            "tank_count": 4,
            "lot_weight_grams": 18400000000,
            "lot_cents": 612000,
            "received_on": "2028-11-10",
        },
    ),
    (
        "methanol_purity_assay",
        "passed>analysed",
        {
            "code": "MPA-42",
            "purity_bp": 9985,
            "water_content_bp": 42,
            "sample_count": 12,
            "assay_cents": 84500,
            "sampled_on": "2028-11-09",
        },
    ),
    (
        "methanol_tank_cleaning_certificate",
        "certified>cleaning",
        {
            "code": "MTCC-53",
            "cleaning_kind": "methanol_rinse",
            "previous_cargo": "Vegetable oil",
            "tank_count": 6,
            "cleaning_cents": 298000,
            "cleaned_on": "2028-11-08",
        },
    ),
    (
        "methanol_vapour_recovery_record",
        "completed>connected",
        {
            "code": "MVRR-64",
            "recovery_method": "vapour_return_line",
            "recovered_grams": 9200000,
            "recovery_bp": 9640,
            "recovery_cents": 176000,
            "recovered_on": "2028-11-14",
        },
    ),
    (
        "methanol_dangerous_goods_declaration",
        "rejected>declared",
        {
            "code": "MDGD-75",
            "hazard_class": "flammable_toxic",
            "un_code": "UN1230",
            "package_count": 240,
            "declaration_cents": 38500,
            "declared_on": "2028-11-07",
        },
    ),
    (
        "methanol_tank_farm_receipt",
        "contaminated>received",
        {
            "code": "MTFR-86",
            "tank_farm_name": "Harbour chemical terminal",
            "tank_count": 6,
            "stored_weight_grams": 18400000000,
            "storage_cents": 455000,
            "received_on": "2028-11-11",
        },
    ),
    (
        "methanol_bunkering_delivery",
        "completed>stemmed",
        {
            "code": "MBD-97",
            "vessel_name": "MV Aurora Star",
            "hose_count": 3,
            "delivery_grams": 2400000000,
            "bunkering_cents": 689000,
            "delivered_on": "2028-11-16",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_methanol_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_methanol_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "methanol_consignment",
        {
            "reference": "MTH-481-R1",
            "grade_kind": "aa_grade",
            "carriage_kind": "chemical_tanker",
            "freight_cents": 4825000,
        },
        {
            "reference": "MTH-481-R2",
            "grade_kind": "fuel_grade",
            "carriage_kind": "chemical_tanker",
            "freight_cents": 3910000,
        },
    )
    child = seed(
        "methanol_shore_tank_lot",
        methanol_consignment=pid,
        code="MSTL-31-R1",
        terminal_name="North jetty tank farm",
        tank_count=4,
        lot_cents=612000,
    )
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "received")
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "stored")
    engine.transition(ACTOR, "methanol_shore_tank_lot", child["id"], "loaded")
    seed(
        "methanol_purity_assay",
        methanol_consignment=pid,
        code="MPA-42-R1",
        assay_cents=84500,
    )
    assert methanol_logistics_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"contracted": 1, "cancelled": 1},
        "shore_tank_lot_by_terminal_name": {"North jetty tank farm": 1},
        "purity_assays_by_state": {"sampled": 1},
    }
    assert methanol_logistics_by_grade_kind(engine, ACTOR) == {
        "freight_cents_by_grade_kind": {"aa_grade": 4825000},
        "freight_total_cents": 8735000,
        "freight_known": 2,
    }
    assert methanol_logistics_shore_tank_lot_costs(engine, ACTOR) == {
        "loaded_shore_tank_lot_totals": {
            "lot_cents": 612000,
            "tank_count": 4,
        },
        "assay_cents_by_state": {"sampled": 84500},
    }
