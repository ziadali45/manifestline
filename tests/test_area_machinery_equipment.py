"""Outcome tests for the machinery_equipment catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_machinery_equipment import REGISTRY

BEHAVIOUR_CASES = (
    (
        "machinery_shipment",
        "delivered>crated",
        {
            "reference": "ME-100",
            "machine_type": "lathe",
            "manufacturer": "Kessler Werke",
            "unit_count": 4,
            "weight_grams": 12800000,
            "freight_cents": 980000,
            "dispatch_on": "2027-04-06",
            "oversize": True,
        },
    ),
    (
        "machinery_crating_job",
        "completed>building",
        {
            "code": "CJ-7",
            "crate_count": 4,
            "timber_grade": "ISPM-15 pine",
            "crating_cents": 260000,
            "crated_on": "2027-04-03",
            "moisture_barrier": True,
        },
    ),
    (
        "machinery_installation_job",
        "accepted>installing",
        {
            "code": "IJ-12",
            "site_name": "10th of Ramadan plant",
            "engineer_name": "M. Adel",
            "day_count": 9,
            "installation_cents": 540000,
            "starts_on": "2027-05-03",
        },
    ),
    (
        "machinery_spare_parts_kit",
        "delivered>packed",
        {
            "code": "SP-4",
            "kit_name": "lathe wear kit",
            "part_count": 86,
            "weight_grams": 240000,
            "value_cents": 315000,
            "packed_on": "2027-04-04",
        },
    ),
    (
        "machinery_acceptance_test",
        "passed>running",
        {
            "code": "AT-9",
            "test_name": "spindle accuracy run",
            "run_count": 6,
            "pass_bp": 10000,
            "fee_cents": 210000,
            "tested_on": "2027-05-12",
            "witnessed": True,
        },
    ),
    (
        "machinery_warranty_claim",
        "repaired>diagnosing",
        {
            "code": "WC-3",
            "fault": "motor",
            "downtime_hours": 31,
            "claim_cents": 475000,
            "raised_on": "2027-06-02",
        },
    ),
    (
        "machinery_rigging_job",
        "set_down>rigging",
        {
            "code": "RJ-6",
            "rigger_name": "Port Rigging Co",
            "sling_count": 8,
            "crane_capacity_grams": 50000000,
            "rigging_cents": 330000,
            "rigged_on": "2027-04-05",
        },
    ),
    (
        "machinery_dimension_survey",
        "reported>measuring",
        {
            "code": "DS-2",
            "length_mm": 4200,
            "width_mm": 2100,
            "height_mm": 2300,
            "survey_fee_cents": 75000,
            "surveyed_on": "2027-04-01",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_machinery_equipment_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_machinery_equipment_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "machinery_shipment",
        reference="ME-R1",
        machine_type="lathe",
        manufacturer="Kessler Werke",
        unit_count=4,
        freight_cents=980000,
    )
    returned = seed(
        "machinery_shipment",
        reference="ME-R2",
        machine_type="press",
        manufacturer="Braga Presses",
        unit_count=2,
        freight_cents=640000,
    )
    for state in ("held", "returned"):
        engine.transition(ACTOR, "machinery_shipment", returned["id"], state)
    test = seed(
        "machinery_acceptance_test",
        machinery_shipment=shipment["id"],
        code="AT-R1",
        test_name="spindle accuracy run",
        run_count=6,
        fee_cents=210000,
    )
    for state in ("running", "passed"):
        engine.transition(ACTOR, "machinery_acceptance_test", test["id"], state)
    seed(
        "machinery_warranty_claim",
        machinery_shipment=shipment["id"],
        code="WC-R1",
        fault="motor",
        claim_cents=475000,
    )
    assert REGISTRY["machinery-equipment-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"booked": 1, "returned": 1},
        "acceptance_tests_by_state": {"passed": 1},
        "warranty_claims_by_state": {"raised": 1},
    }
    assert REGISTRY["machinery-freight-by-machine-type"](engine, ACTOR) == {
        "freight_cents_by_machine_type": {"lathe": 980000},
        "freight": 1620000,
        "freight_known": 2,
    }
    assert REGISTRY["machinery-test-and-warranty"](engine, ACTOR) == {
        "passed_test_totals": {"run_count": 6, "fee_cents": 210000},
        "claim_cents_by_state": {"raised": 475000},
    }
