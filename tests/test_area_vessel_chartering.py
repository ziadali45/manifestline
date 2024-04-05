"""Outcome tests for the vessel_chartering catalogue area."""

from conftest import ACTOR
from manifestline.engine import Engine
from manifestline.reports_vessel_chartering import (
    vessel_chartering_by_charter_kind,
    vessel_chartering_hire_costs,
    vessel_chartering_pipeline,
)


def test_vessel_charter_fixture_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_fixture",
        "redelivered>fixed",
        reference="VCH-905",
        charter_kind="time",
        vessel_kind="bulk",
        deadweight_grams=58000000000,
        freight_cents=6720000,
        laycan_on="2027-11-08",
    )


def test_vessel_charter_hire_statement_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_hire_statement",
        "paid>issued",
        code="VHS-44",
        hire_day_count=30,
        offhire_bp=320,
        invoice_count=2,
        hire_cents=1350000,
        issued_on="2027-11-09",
    )


def test_vessel_charter_offhire_event_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_offhire_event",
        "credited>investigated",
        code="VOE-18",
        cause="breakdown",
        lost_day_count=3,
        deduction_bp=10000,
        offhire_cents=135000,
        reported_on="2027-11-10",
    )


def test_vessel_charter_bunker_survey_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_bunker_survey",
        "agreed>sounded",
        code="VBS-57",
        tank_count=14,
        bunker_grams=920000000,
        sounding_count=28,
        survey_cents=98000,
        sounded_on="2027-11-11",
    )


def test_vessel_charter_speed_claim_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_speed_claim",
        "settled>analysed",
        code="VSC-26",
        voyage_count=4,
        speed_shortfall_bp=480,
        weather_day_count=6,
        claim_cents=284000,
        lodged_on="2027-11-12",
    )


def test_vessel_charter_delivery_notice_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_delivery_notice",
        "accepted>sent",
        code="VDN-69",
        port_name="Port of Kestrel",
        tender_count=1,
        waiting_bp=720,
        notice_cents=36500,
        sent_on="2027-11-13",
    )


def test_vessel_charter_redelivery_survey_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_redelivery_survey",
        "passed>inspected",
        code="VRS-82",
        hold_count=7,
        damage_count=2,
        photo_count=96,
        redelivery_cents=112000,
        inspected_on="2027-11-14",
    )


def test_vessel_charter_commission_behaviour(behaviour) -> None:
    behaviour(
        "vessel_charter_commission",
        "paid>invoiced",
        code="VCM-33",
        broker_name="Harbourline Brokers",
        commission_bp=125,
        invoice_count=3,
        commission_cents=84000,
        invoiced_on="2027-11-15",
    )


def test_vessel_chartering_reports_exact(engine: Engine, seed) -> None:
    parent = seed(
        "vessel_charter_fixture",
        reference="VCH-905-R1",
        charter_kind="time",
        vessel_kind="bulk",
        freight_cents=6720000,
    )
    cancelled = seed(
        "vessel_charter_fixture",
        reference="VCH-905-R2",
        charter_kind="voyage",
        vessel_kind="bulk",
        freight_cents=2480000,
    )
    engine.transition(ACTOR, "vessel_charter_fixture", cancelled["id"], "cancelled")
    child = seed(
        "vessel_charter_hire_statement",
        vessel_charter_fixture=parent["id"],
        code="VHS-44-R1",
        hire_day_count=30,
        hire_cents=1350000,
    )
    engine.transition(ACTOR, "vessel_charter_hire_statement", child["id"], "issued")
    engine.transition(ACTOR, "vessel_charter_hire_statement", child["id"], "paid")
    seed(
        "vessel_charter_redelivery_survey",
        vessel_charter_fixture=parent["id"],
        code="VRS-82-R1",
        redelivery_cents=112000,
    )
    seed(
        "vessel_charter_offhire_event",
        vessel_charter_fixture=parent["id"],
        code="VOE-18-R1",
        cause="breakdown",
        offhire_cents=135000,
    )
    assert vessel_chartering_pipeline(engine, ACTOR) == {
        "fixtures_by_state": {"negotiated": 1, "cancelled": 1},
        "vessel_charter_offhire_event_by_cause": {"breakdown": 1},
        "vessel_charter_redelivery_survey_by_state": {"scheduled": 1},
    }
    assert vessel_chartering_by_charter_kind(engine, ACTOR) == {
        "freight_cents_by_charter_kind": {"time": 6720000},
        "freight_total_cents": 9200000,
        "freight_known": 2,
    }
    assert vessel_chartering_hire_costs(engine, ACTOR) == {
        "paid_vessel_charter_hire_statement_totals": {"hire_cents": 1350000, "hire_day_count": 30},
        "redelivery_cents_by_state": {"scheduled": 112000},
    }
