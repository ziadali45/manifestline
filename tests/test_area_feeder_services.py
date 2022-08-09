"""Outcome tests for the feeder_services catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_feeder_services import REGISTRY


def test_feeder_service_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "feeder_service",
        {
            "code": "FDR-BAL",
            "name": "Baltic Loop",
            "rotation": "DEHAM-PLGDN-SESTO",
            "frequency": "weekly",
            "capacity_teu": 850,
            "reefer_plugs": True,
            "start_on": "2027-04-05",
        },
        invalid="suspended",
        valid="active",
        duplicate=True,
    )


def test_feeder_voyage_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "feeder_voyage",
        {
            "reference": "FV-114",
            "vessel_name": "MV Kestrel",
            "voyage_number": "114N",
            "etd_on": "2027-04-06",
            "eta_on": "2027-04-09",
            "teu_loaded": 640,
            "teu_discharged": 512,
        },
        invalid="arrived",
        valid="departed",
        duplicate=True,
    )


def test_transhipment_connection_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "transhipment_connection",
        {
            "hub_port": "DEHAM",
            "priority": "guaranteed",
            "dwell_hours": 36,
            "cost_cents": 42000,
        },
        invalid="loaded",
        valid="confirmed",
    )


def test_feeder_slot_allocation_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "feeder_slot_allocation",
        {
            "code": "SLOT-8",
            "partner": "Nordic Feeders",
            "allocated_teu": 120,
            "used_teu": 96,
            "slot_rate_cents": 18500,
            "valid_from": "2027-04-01",
            "valid_to": "2027-06-30",
        },
        invalid="exhausted",
        valid="confirmed",
        duplicate=True,
    )


def test_hub_dwell_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "hub_dwell_record",
        {
            "arrived_on": "2027-04-07",
            "dwell_hours": 41,
            "storage_cents": 9600,
        },
        invalid="closed",
        valid="released",
    )


def test_feeder_rate_agreement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "feeder_rate_agreement",
        {
            "reference": "FRA-17",
            "origin_port": "PLGDN",
            "destination_port": "DEHAM",
            "rate_cents_per_teu": 18500,
            "valid_from": "2027-04-01",
            "valid_to": "2027-09-30",
        },
        invalid="active",
        valid="agreed",
        duplicate=True,
    )


def test_missed_connection_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "missed_connection_case",
        {
            "reference": "MCC-5",
            "reason": "late_arrival",
            "affected_teu": 14,
            "extra_cost_cents": 27500,
            "rebooked_on": "2027-04-08",
        },
        invalid="compensated",
        valid="rebooked",
        duplicate=True,
    )


def test_feeder_performance_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "feeder_performance_review",
        {
            "code": "FPR-Q1",
            "period_label": "2027-Q1",
            "on_time_bp": 8730,
            "rollover_bp": 420,
            "reviewer": "L. Berg",
            "reviewed_on": "2027-04-12",
        },
        invalid="closed",
        valid="completed",
        duplicate=True,
    )


def test_feeder_services_reports_exact(engine: Engine) -> None:
    service = make(
        engine,
        "feeder_service",
        code="FDR-R1",
        name="Baltic Loop",
        frequency="weekly",
        capacity_teu=850,
    )
    engine.transition(ACTOR, "feeder_service", service["id"], "active")
    voyage = make(
        engine,
        "feeder_voyage",
        feeder_service=service["id"],
        reference="FV-R1",
        vessel_name="MV Kestrel",
        teu_loaded=640,
        teu_discharged=512,
    )
    for state in ("departed", "arrived", "completed"):
        engine.transition(ACTOR, "feeder_voyage", voyage["id"], state)
    connection = make(
        engine,
        "transhipment_connection",
        feeder_voyage=voyage["id"],
        hub_port="DEHAM",
        priority="guaranteed",
        dwell_hours=36,
        cost_cents=42000,
    )
    engine.transition(ACTOR, "transhipment_connection", connection["id"], "confirmed")
    engine.transition(ACTOR, "transhipment_connection", connection["id"], "loaded")
    slot = make(
        engine,
        "feeder_slot_allocation",
        feeder_service=service["id"],
        code="SLOT-R1",
        partner="Nordic Feeders",
        allocated_teu=120,
        used_teu=96,
        slot_rate_cents=18500,
    )
    engine.transition(ACTOR, "feeder_slot_allocation", slot["id"], "confirmed")
    missed = make(
        engine,
        "missed_connection_case",
        transhipment_connection=connection["id"],
        reference="MCC-R1",
        reason="late_arrival",
        affected_teu=14,
        extra_cost_cents=27500,
    )
    engine.transition(ACTOR, "missed_connection_case", missed["id"], "rebooked")
    engine.transition(ACTOR, "missed_connection_case", missed["id"], "compensated")
    assert REGISTRY["feeder-pipeline"](engine, ACTOR) == {
        "services_by_state": {"active": 1},
        "voyages_by_state": {"completed": 1},
        "connections_by_state": {"loaded": 1},
    }
    assert REGISTRY["feeder-slot-revenue"](engine, ACTOR) == {
        "slot_cents_by_partner": {"Nordic Feeders": 18500},
        "connection_cents_by_hub": {"DEHAM": 42000},
        "slot_rate_total": 18500,
        "slot_rate_total_known": 1,
    }
    assert REGISTRY["feeder-performance"](engine, ACTOR) == {
        "voyage_teu_totals": {"teu_loaded": 640, "teu_discharged": 512},
        "missed_connection_totals": {"extra_cost_cents": 27500, "affected_teu": 14},
    }
