"""Outcome tests for the subsea_cable_logistics catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_subsea_cable_logistics import (
    subsea_cable_logistics_by_cable_kind,
    subsea_cable_logistics_drum_load_costs,
    subsea_cable_logistics_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "subsea_cable_project",
        "commissioned>surveyed",
        {
            "reference": "SCL-720",
            "cable_kind": "hvdc",
            "route_zone": "north_sea",
            "segment_count": 14,
            "freight_cents": 6940000,
            "sail_on": "2027-09-02",
        },
    ),
    (
        "subsea_cable_route_survey",
        "approved>sailing",
        {
            "code": "SCR-21",
            "survey_vessel": "Meridian Surveyor",
            "track_length_mm": 420000000,
            "sample_count": 86,
            "survey_cents": 376000,
            "surveyed_on": "2027-09-03",
        },
    ),
    (
        "subsea_cable_drum_load",
        "shipped>spooled",
        {
            "code": "SCD-32",
            "drum_kind": "carousel",
            "cable_length_mm": 48000000,
            "drum_count": 3,
            "loading_cents": 214000,
            "loaded_on": "2027-09-04",
        },
    ),
    (
        "subsea_cable_lay_operation",
        "completed>paying_out",
        {
            "code": "SCLAY-47",
            "burial_depth_mm": 1500,
            "cable_weight_grams": 92000000,
            "joint_count": 5,
            "lay_cents": 842000,
            "laid_on": "2027-09-06",
        },
    ),
    (
        "subsea_cable_jointing",
        "passed>stripped",
        {
            "code": "SCJ-58",
            "joint_kind": "field",
            "fibre_count": 48,
            "splice_loss_bp": 12,
            "jointing_cents": 168000,
            "jointed_on": "2027-09-07",
        },
    ),
    (
        "subsea_cable_shore_landing",
        "accepted>pulled",
        {
            "code": "SCS-19",
            "beach_name": "Kestrel Bay",
            "duct_count": 4,
            "pull_length_mm": 1800000,
            "landing_cents": 297000,
            "landed_on": "2027-09-08",
        },
    ),
    (
        "subsea_cable_repair_mobilisation",
        "spliced>mobilised",
        {
            "code": "SCM-66",
            "grapnel_count": 3,
            "recovered_length_mm": 26000000,
            "repair_cents": 623000,
            "mobilised_on": "2027-09-09",
        },
    ),
    (
        "subsea_cable_armour_inspection",
        "passed>inspected",
        {
            "code": "SCA-73",
            "wire_count": 112,
            "corrosion_bp": 340,
            "inspection_cents": 94000,
            "inspected_on": "2027-09-05",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_subsea_cable_logistics_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_subsea_cable_logistics_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "subsea_cable_project",
        {
            "reference": "SCL-720-R1",
            "cable_kind": "hvdc",
            "route_zone": "north_sea",
            "freight_cents": 6940000,
        },
        {
            "reference": "SCL-720-R2",
            "cable_kind": "fibre_optic",
            "route_zone": "north_sea",
            "freight_cents": 1580000,
        },
    )
    child = seed(
        "subsea_cable_drum_load",
        subsea_cable_project=pid,
        code="SCD-32-R1",
        drum_kind="carousel",
        drum_count=3,
        loading_cents=214000,
    )
    engine.transition(ACTOR, "subsea_cable_drum_load", child["id"], "spooled")
    engine.transition(ACTOR, "subsea_cable_drum_load", child["id"], "secured")
    engine.transition(ACTOR, "subsea_cable_drum_load", child["id"], "loaded")
    engine.transition(ACTOR, "subsea_cable_drum_load", child["id"], "shipped")
    seed(
        "subsea_cable_lay_operation",
        subsea_cable_project=pid,
        code="SCLAY-47-R1",
        lay_cents=842000,
    )
    assert subsea_cable_logistics_pipeline(engine, ACTOR) == {
        "projects_by_state": {"booked": 1, "cancelled": 1},
        "subsea_cable_drum_load_by_drum_kind": {"carousel": 1},
        "subsea_cable_lay_operation_by_state": {"positioned": 1},
    }
    assert subsea_cable_logistics_by_cable_kind(engine, ACTOR) == {
        "freight_cents_by_cable_kind": {"hvdc": 6940000},
        "freight_total_cents": 8520000,
        "freight_known": 2,
    }
    assert subsea_cable_logistics_drum_load_costs(engine, ACTOR) == {
        "shipped_subsea_cable_drum_load_totals": {"loading_cents": 214000, "drum_count": 3},
        "lay_cents_by_state": {"positioned": 842000},
    }
