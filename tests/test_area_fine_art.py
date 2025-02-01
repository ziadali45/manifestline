"""Outcome tests for the fine_art catalogue area."""

import pytest

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_fine_art import REGISTRY

BEHAVIOUR_CASES = (
    (
        "fine_art_shipment",
        "delivered>condition_checked",
        {
            "reference": "FA-100",
            "lender": "Cairo Museum",
            "borrower": "Berlin Gallery",
            "piece_count": 2,
            "freight_cents": 890000,
            "dispatch_on": "2027-05-03",
        },
    ),
    (
        "fine_art_piece",
        "crated>condition_checked",
        {
            "code": "FP-21",
            "title": "Nile at Dusk",
            "artist": "A. Ragheb",
            "medium": "oil",
            "insured_value_cents": 50000000,
            "width_mm": 1200,
            "height_mm": 900,
        },
    ),
    (
        "fine_art_condition_check",
        "reported>examining",
        {
            "code": "FC-8",
            "examiner": "Dr. L. Weiss",
            "finding_count": 2,
            "fee_cents": 120000,
            "examined_on": "2027-04-28",
        },
    ),
    (
        "fine_art_crate",
        "packed>built",
        {
            "code": "FK-6",
            "crate_material": "timber",
            "internal_width_mm": 1400,
            "internal_height_mm": 1100,
            "build_cost_cents": 180000,
            "built_on": "2027-04-30",
        },
    ),
    (
        "fine_art_courier_assignment",
        "travelling>briefed",
        {
            "code": "FU-2",
            "courier_name": "K. Brandt",
            "travel_cost_cents": 64000,
            "fee_cents": 150000,
            "departs_on": "2027-05-03",
        },
    ),
    (
        "fine_art_insurance_valuation",
        "bound>valued",
        {
            "code": "FV-4",
            "total_value_cents": 70000000,
            "premium_bp": 180,
            "premium_cents": 1260000,
            "valued_on": "2027-04-25",
            "valid_until": "2027-10-25",
        },
    ),
    (
        "fine_art_loan_agreement",
        "active>signed",
        {
            "code": "FL-9",
            "lender": "Cairo Museum",
            "borrower": "Berlin Gallery",
            "loan_fee_cents": 750000,
            "starts_on": "2027-05-10",
            "ends_on": "2027-09-10",
        },
    ),
    (
        "fine_art_installation_job",
        "installed>rigging",
        {
            "code": "FI-3",
            "venue": "Berlin Gallery hall 2",
            "crew_size": 4,
            "install_fee_cents": 230000,
            "installed_on": "2027-05-12",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_fine_art_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_fine_art_reports_exact(engine: Engine, seed) -> None:
    shipment = seed(
        "fine_art_shipment",
        reference="FA-R1",
        lender="Cairo Museum",
        borrower="Berlin Gallery",
        piece_count=2,
        freight_cents=890000,
    )
    piece = seed(
        "fine_art_piece",
        fine_art_shipment=shipment["id"],
        code="FP-R1",
        title="Nile at Dusk",
        artist="A. Ragheb",
        medium="oil",
        insured_value_cents=50000000,
    )
    returned = seed(
        "fine_art_piece",
        fine_art_shipment=shipment["id"],
        code="FP-R2",
        title="Bronze Figure",
        artist="M. Mokhtar",
        medium="bronze",
        insured_value_cents=20000000,
    )
    for state in ("condition_checked", "crated", "in_transit", "installed", "returned"):
        engine.transition(ACTOR, "fine_art_piece", returned["id"], state)
    seed(
        "fine_art_condition_check",
        fine_art_piece=piece["id"],
        code="FC-R1",
        examiner="Dr. L. Weiss",
    )
    crate = seed(
        "fine_art_crate",
        fine_art_piece=piece["id"],
        code="FK-R1",
        crate_material="timber",
        internal_width_mm=1400,
        build_cost_cents=180000,
    )
    for state in ("built", "packed", "sealed"):
        engine.transition(ACTOR, "fine_art_crate", crate["id"], state)
    seed(
        "fine_art_loan_agreement",
        fine_art_shipment=shipment["id"],
        code="FL-R1",
        lender="Cairo Museum",
        borrower="Berlin Gallery",
        loan_fee_cents=750000,
    )
    assert REGISTRY["fine-art-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"planned": 1},
        "pieces_by_state": {"registered": 1, "returned": 1},
        "condition_checks_by_state": {"scheduled": 1},
    }
    assert REGISTRY["fine-art-value-by-medium"](engine, ACTOR) == {
        "insured_value_cents_by_medium": {"oil": 50000000},
        "insured_value": 70000000,
        "insured_value_known": 2,
    }
    assert REGISTRY["fine-art-crate-and-loan"](engine, ACTOR) == {
        "sealed_crate_totals": {"build_cost_cents": 180000, "internal_width_mm": 1400},
        "loan_fee_cents_by_state": {"drafted": 750000},
    }
