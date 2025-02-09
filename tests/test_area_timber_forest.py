"""Outcome tests for the timber_forest catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_timber_forest import REGISTRY

BEHAVIOUR_CASES = (
    (
        "timber_shipment",
        "delivered>confirmed",
        {
            "reference": "TS-100",
            "species": "pine",
            "origin_forest": "Karelia concession 4",
            "log_count": 840,
            "freight_cents": 420000,
            "load_on": "2027-03-01",
        },
    ),
    (
        "harvest_permit",
        "expired>approved",
        {
            "reference": "HP-21",
            "issuing_authority": "Regional Forestry Office",
            "concession_code": "KAR-04",
            "concession_area_hectares": 240,
            "valid_from": "2027-01-01",
            "valid_until": "2027-12-31",
            "fee_cents": 15000,
        },
    ),
    (
        "log_scaling_record",
        "closed>reviewed",
        {
            "code": "LS-7",
            "scaler": "J. Novak",
            "log_count": 840,
            "gross_volume_centi": 61250,
            "defect_bp": 450,
            "scaling_cents": 28000,
            "scaled_on": "2027-02-20",
        },
    ),
    (
        "forest_health_certificate",
        "expired>issued",
        {
            "reference": "FHC-3",
            "treatment": "heat",
            "inspector": "A. Lindqvist",
            "issued_on": "2027-02-22",
            "expires_on": "2027-05-22",
            "fee_cents": 9500,
        },
    ),
    (
        "chain_of_custody_record",
        "closed>verified",
        {
            "reference": "COC-9",
            "scheme": "fsc",
            "custodian": "North Timber Oy",
            "transfer_on": "2027-02-24",
            "audit_cents": 32000,
        },
    ),
    (
        "kiln_drying_batch",
        "failed>drying",
        {
            "code": "KD-12",
            "target_moisture_bp": 1200,
            "starting_moisture_bp": 3800,
            "duration_hours": 96,
            "drying_cents": 54000,
            "started_on": "2027-02-10",
        },
    ),
    (
        "timber_grading_report",
        "final>issued",
        {
            "code": "TG-5",
            "grade": "a",
            "grader": "P. Saarinen",
            "board_count": 3200,
            "rejected_count": 47,
            "fee_cents": 9000,
            "graded_on": "2027-02-18",
        },
    ),
    (
        "log_yard_receipt",
        "released>received",
        {
            "reference": "LYR-31",
            "yard_name": "Portside Log Yard",
            "received_log_count": 838,
            "moisture_bp": 2100,
            "received_on": "2027-02-27",
            "storage_cents": 17500,
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_timber_forest_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_timber_forest_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "timber_shipment",
        reference="TS-R1",
        species="pine",
        origin_forest="Karelia concession 4",
        log_count=840,
        freight_cents=420000,
    )
    cancelled = seed(
        "timber_shipment",
        reference="TS-R2",
        species="oak",
        origin_forest="Vistula concession 2",
        log_count=210,
        freight_cents=100000,
    )
    engine.transition(ACTOR, "timber_shipment", cancelled["id"], "cancelled")
    permit = seed(
        "harvest_permit",
        timber_shipment=shipment["id"],
        reference="HP-R1",
        issuing_authority="Regional Forestry Office",
        concession_area_hectares=240,
        valid_from="2027-01-01",
        fee_cents=15000,
    )
    engine.transition(ACTOR, "harvest_permit", permit["id"], "approved")
    seed(
        "timber_grading_report",
        timber_shipment=shipment["id"],
        code="TG-R1",
        grade="a",
        grader="P. Saarinen",
        fee_cents=9000,
    )
    assert REGISTRY["timber-forest-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"requested": 1, "cancelled": 1},
        "permits_by_state": {"approved": 1},
        "grading_by_grade": {"a": 1},
    }
    assert REGISTRY["timber-freight-by-species"](engine, ACTOR) == {
        "freight_cents_by_species": {"pine": 420000},
        "shipments_by_species": {"pine": 1, "oak": 1},
        "freight_total": 520000,
        "freight_total_known": 2,
    }
    assert REGISTRY["timber-compliance-costs"](engine, ACTOR) == {
        "approved_permit_totals": {"fee_cents": 15000, "concession_area_hectares": 240},
        "grading_fee_cents_by_state": {"drafted": 9000},
    }
