"""Outcome tests for the oil_spill_response catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_oil_spill_response import (
    oil_spill_response_by_oil_kind,
    oil_spill_response_pipeline,
    oil_spill_response_recovery_costs,
)

BEHAVIOUR_CASES = (
    (
        "oil_spill_incident",
        "closed>contained",
        {
            "reference": "OIL-720",
            "oil_kind": "crude",
            "source": "vessel",
            "spill_grams": 840000000,
            "freight_cents": 2950000,
            "reported_on": "2027-08-05",
        },
    ),
    (
        "oil_spill_boom_deployment",
        "recovered>deployed",
        {
            "code": "OSB-18",
            "boom_kind": "harbour",
            "boom_length_mm": 1200000,
            "section_count": 24,
            "deployment_cents": 386000,
            "deployed_on": "2027-08-05",
        },
    ),
    (
        "oil_spill_skimmer_run",
        "completed>skimming",
        {
            "code": "OSS-27",
            "skimmer_kind": "weir",
            "recovered_grams": 126000000,
            "recovery_bp": 1500,
            "run_cents": 514000,
            "run_on": "2027-08-06",
        },
    ),
    (
        "oil_spill_dispersant_application",
        "closed>sprayed",
        {
            "code": "OSD-09",
            "product_name": "SeaClean dispersant",
            "dispersant_grams": 4500000,
            "coverage_bp": 6200,
            "sortie_count": 3,
            "application_cents": 267000,
            "applied_on": "2027-08-07",
        },
    ),
    (
        "oil_spill_shoreline_survey",
        "cleared>surveyed",
        {
            "code": "OSH-33",
            "shoreline_kind": "marsh",
            "oiled_length_mm": 3400000,
            "sample_count": 48,
            "survey_cents": 118000,
            "surveyed_on": "2027-08-08",
        },
    ),
    (
        "oil_spill_wildlife_rescue",
        "released>captured",
        {
            "code": "OSW-51",
            "species_group": "seabird",
            "animal_count": 132,
            "released_count": 97,
            "rescue_cents": 203000,
            "rescued_on": "2027-08-09",
        },
    ),
    (
        "oil_spill_waste_disposal",
        "disposed>manifested",
        {
            "code": "OWD-64",
            "waste_kind": "oiled_sand",
            "waste_grams": 96000000,
            "load_count": 18,
            "disposal_cents": 342000,
            "disposed_on": "2027-08-12",
        },
    ),
    (
        "oil_spill_claim",
        "paid>assessed",
        {
            "code": "OSC-77",
            "claimant_name": "North Bay fishers cooperative",
            "claim_kind": "fisheries",
            "evidence_count": 26,
            "claimed_cents": 1840000,
            "filed_on": "2027-08-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_oil_spill_response_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_oil_spill_response_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "oil_spill_incident",
        {
            "reference": "OIL-720-R1",
            "oil_kind": "crude",
            "source": "vessel",
            "freight_cents": 2950000,
        },
        {
            "reference": "OIL-720-R2",
            "oil_kind": "diesel",
            "source": "vessel",
            "freight_cents": 1125000,
        },
    )
    child = seed(
        "oil_spill_skimmer_run",
        oil_spill_incident=pid,
        code="OSS-27-R1",
        skimmer_kind="weir",
        recovered_grams=126000000,
        run_cents=514000,
    )
    engine.transition(ACTOR, "oil_spill_skimmer_run", child["id"], "skimming")
    engine.transition(ACTOR, "oil_spill_skimmer_run", child["id"], "offloaded")
    engine.transition(ACTOR, "oil_spill_skimmer_run", child["id"], "completed")
    seed(
        "oil_spill_waste_disposal",
        oil_spill_incident=pid,
        code="OWD-64-R1",
        waste_kind="oiled_sand",
        disposal_cents=342000,
    )
    assert oil_spill_response_pipeline(engine, ACTOR) == {
        "incidents_by_state": {"reported": 1, "cancelled": 1},
        "oil_spill_skimmer_run_by_skimmer_kind": {"weir": 1},
        "oil_spill_waste_disposal_by_state": {"collected": 1},
    }
    assert oil_spill_response_by_oil_kind(engine, ACTOR) == {
        "freight_cents_by_oil_kind": {"crude": 2950000},
        "freight_total_cents": 4075000,
        "freight_known": 2,
    }
    assert oil_spill_response_recovery_costs(engine, ACTOR) == {
        "completed_oil_spill_skimmer_run_totals": {
            "recovered_grams": 126000000,
            "run_cents": 514000,
        },
        "disposal_cents_by_state": {"collected": 342000},
    }
