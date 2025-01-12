"""Outcome tests for the carbon_capture catalogue area."""

import pytest

from conftest import ACTOR, seed_pair
from manifestline.engine import Engine
from manifestline.reports_carbon_capture import (
    carbon_capture_by_source,
    carbon_capture_injection_costs,
    carbon_capture_pipeline,
)

BEHAVIOUR_CASES = (
    (
        "co2_capture_consignment",
        "injected>loaded",
        {
            "reference": "CC-410",
            "source_type": "post_combustion",
            "capture_medium": "amine",
            "shipment_grams": 18400000,
            "freight_cents": 965000,
            "load_on": "2027-10-04",
        },
    ),
    (
        "co2_pipeline_booking",
        "completed>confirmed",
        {
            "code": "CPB-18",
            "pipeline_name": "north trunk line",
            "inlet_purity_bp": 9850,
            "booked_grams": 17500000,
            "booking_cents": 412000,
            "window_on": "2027-10-05",
        },
    ),
    (
        "co2_purity_assay",
        "certified>analysed",
        {
            "code": "CPA-27",
            "assay_method": "chromatography",
            "impurity_count": 3,
            "assay_cents": 28400,
            "sampled_on": "2027-10-03",
        },
    ),
    (
        "co2_storage_injection",
        "sealed>pressurised",
        {
            "code": "CSI-09",
            "well_name": "saline aquifer well 4",
            "well_depth_mm": 2450000,
            "injected_grams": 17900000,
            "injection_cents": 538000,
            "injected_on": "2027-10-09",
        },
    ),
    (
        "co2_monitoring_survey",
        "reported>approved",
        {
            "code": "CMS-33",
            "survey_type": "seismic",
            "sensor_count": 240,
            "plume_radius_mm": 1850000,
            "survey_cents": 127500,
            "surveyed_on": "2027-10-12",
        },
    ),
    (
        "co2_credit_issuance",
        "retired>verified",
        {
            "code": "CCI-51",
            "registry_name": "voluntary carbon registry",
            "credit_count": 18400,
            "vintage_year": 2027,
            "issuance_cents": 69200,
            "issued_on": "2027-11-02",
        },
    ),
    (
        "co2_leak_response",
        "closed>contained",
        {
            "code": "CLR-06",
            "severity": "minor",
            "vented_grams": 42000,
            "response_cents": 91300,
            "detected_on": "2027-10-07",
        },
    ),
    (
        "co2_compressor_service",
        "returned>in_progress",
        {
            "code": "CCS-44",
            "compressor_tag": "booster compressor B2",
            "downtime_hours": 36,
            "seal_kit_count": 4,
            "service_cents": 156800,
            "serviced_on": "2027-10-15",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_carbon_capture_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)


def test_carbon_capture_reports_exact(engine: Engine, seed) -> None:
    pid = seed_pair(
        engine,
        seed,
        "co2_capture_consignment",
        {
            "reference": "CC-R1",
            "source_type": "post_combustion",
            "capture_medium": "amine",
            "freight_cents": 965000,
        },
        {
            "reference": "CC-R2",
            "source_type": "direct_air",
            "capture_medium": "solid_sorbent",
            "freight_cents": 388000,
        },
    )
    child = seed(
        "co2_purity_assay",
        co2_capture_consignment=pid,
        code="CPA-R1",
        assay_method="chromatography",
        impurity_count=3,
        assay_cents=28400,
    )
    engine.transition(ACTOR, "co2_purity_assay", child["id"], "analysed")
    engine.transition(ACTOR, "co2_purity_assay", child["id"], "certified")
    seed(
        "co2_pipeline_booking",
        co2_capture_consignment=pid,
        code="CPB-R1",
        pipeline_name="north trunk line",
        booking_cents=412000,
    )
    assert carbon_capture_pipeline(engine, ACTOR) == {
        "consignments_by_state": {"booked": 1, "cancelled": 1},
        "co2_purity_assay_by_assay_method": {"chromatography": 1},
        "co2_pipeline_booking_by_state": {"reserved": 1},
    }
    assert carbon_capture_by_source(engine, ACTOR) == {
        "freight_cents_by_source_type": {"post_combustion": 965000},
        "freight_total_cents": 1353000,
        "freight_known": 2,
    }
    assert carbon_capture_injection_costs(engine, ACTOR) == {
        "certified_co2_purity_assay_totals": {"assay_cents": 28400, "impurity_count": 3},
        "booking_cents_by_state": {"reserved": 412000},
    }
