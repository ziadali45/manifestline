"""Outcome tests for the exhibition_freight catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_exhibition_freight import REGISTRY


def test_exhibition_shipment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibition_shipment",
        "delivered>confirmed",
        reference="EXS-100",
        exhibitor_name="Atlas Machinery",
        fair_name="Hannover Messe",
        venue_city="Hanover",
        freight_cents=640000,
        load_on="2027-04-10",
    )


def test_exhibition_stand_plan_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibition_stand_plan",
        "built>approved",
        code="ESP-4",
        hall_name="Hall 9",
        stand_number="B-214",
        floor_area_centi=4800,
        build_on="2027-04-14",
        dismantle_on="2027-04-24",
        plan_cents=88000,
    )


def test_exhibit_crate_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibit_crate_record",
        "delivered>labelled",
        code="ECR-11",
        crate_label="ATLAS-01",
        contents_summary="demo press unit",
        gross_grams=1250000,
        length_mm=2400,
        width_mm=1200,
        value_cents=8500000,
    )


def test_exhibition_customs_entry_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibition_customs_entry",
        "cleared>lodged",
        reference="ECE-7",
        entry_kind="ata_carnet",
        broker_name="Fair Customs GmbH",
        lodged_on="2027-04-08",
        duty_cents=0,
        reexport_due_on="2027-10-08",
    )


def test_venue_delivery_slot_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "venue_delivery_slot",
        "used>confirmed",
        code="VDS-22",
        venue_name="Messegelande",
        slot_on="2027-04-14",
        slot_start="08:30",
        dock_number="D-6",
        slot_fee_cents=14000,
    )


def test_exhibit_condition_report_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibit_condition_report",
        "closed>reviewed",
        code="ECND-3",
        inspector="K. Weber",
        condition="scuffed",
        photo_count=14,
        reported_on="2027-04-16",
        fee_cents=7500,
    )


def test_exhibition_insurance_cover_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "exhibition_insurance_cover",
        "expired>bound",
        reference="EIC-5",
        insurer_name="Meridian Marine",
        insured_value_cents=8500000,
        premium_cents=127500,
        cover_from="2027-04-10",
        cover_until="2027-05-10",
    )


def test_stand_installation_order_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "stand_installation_order",
        "installed>scheduled",
        reference="SIO-16",
        contractor_name="Standbau Nord",
        install_on="2027-04-14",
        crew_count=6,
        installation_cents=210000,
    )


def test_exhibition_freight_reports_exact(engine: Engine) -> None:
    shipment = make(
        engine,
        "exhibition_shipment",
        reference="EXS-R1",
        exhibitor_name="Atlas Machinery",
        fair_name="Hannover Messe",
        venue_city="Hanover",
        freight_cents=640000,
    )
    cancelled = make(
        engine,
        "exhibition_shipment",
        reference="EXS-R2",
        exhibitor_name="Beta Tools",
        fair_name="Automechanika",
        venue_city="Frankfurt",
        freight_cents=120000,
    )
    engine.transition(ACTOR, "exhibition_shipment", cancelled["id"], "cancelled")
    make(
        engine,
        "exhibit_crate_record",
        exhibition_shipment=shipment["id"],
        code="ECR-R1",
        crate_label="ATLAS-01",
        contents_summary="demo press unit",
    )
    make(
        engine,
        "exhibit_condition_report",
        exhibition_shipment=shipment["id"],
        code="ECND-R1",
        inspector="K. Weber",
        condition="scuffed",
    )
    cover = make(
        engine,
        "exhibition_insurance_cover",
        exhibition_shipment=shipment["id"],
        reference="EIC-R1",
        insurer_name="Meridian Marine",
        insured_value_cents=8500000,
        premium_cents=127500,
    )
    engine.transition(ACTOR, "exhibition_insurance_cover", cover["id"], "bound")
    make(
        engine,
        "exhibition_customs_entry",
        exhibition_shipment=shipment["id"],
        reference="ECE-R1",
        entry_kind="temporary_import",
        broker_name="Fair Customs GmbH",
        duty_cents=23000,
    )
    assert REGISTRY["exhibition-freight-pipeline"](engine, ACTOR) == {
        "shipments_by_state": {"requested": 1, "cancelled": 1},
        "crates_by_state": {"packed": 1},
        "condition_reports_by_condition": {"scuffed": 1},
    }
    assert REGISTRY["exhibition-freight-by-fair"](engine, ACTOR) == {
        "freight_cents_by_fair": {"Hannover Messe": 640000},
        "shipments_by_fair": {"Hannover Messe": 1, "Automechanika": 1},
        "freight_total": 760000,
        "freight_total_known": 2,
    }
    assert REGISTRY["exhibition-cover-costs"](engine, ACTOR) == {
        "bound_cover_totals": {"insured_value_cents": 8500000, "premium_cents": 127500},
        "customs_duty_cents_by_state": {"drafted": 23000},
    }
