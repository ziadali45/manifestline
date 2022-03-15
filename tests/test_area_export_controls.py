"""Outcome tests for the export_controls catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_export_controls import (
    controlled_goods_exposure,
    export_licence_position,
    screening_overrides,
)


def test_licence_application_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "licence_application",
        {
            "reference": "APP-771",
            "applicant": "Nile Precision Industries",
            "goods_description": "CNC milling centres, 5-axis",
            "value_cents": 48500000,
            "submitted_on": "2027-01-18",
            "authority": "Export Control Authority",
        },
        invalid="queried",
        valid="submitted",
        duplicate=True,
    )


def test_export_licence_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "export_licence",
        {
            "number": "EL-2027-0031",
            "destination_country": "DE",
            "licence_kind": "individual",
            "value_cap_cents": 48500000,
            "quantity_cap": 4,
            "valid_from": "2027-02-01",
            "valid_to": "2027-08-31",
        },
        invalid="granted",
        valid="under_review",
        duplicate=True,
    )


def test_licence_condition_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "licence_condition",
        {
            "code": "EL31-C1",
            "condition_kind": "reporting",
            "description": "Quarterly end-use reports to the authority",
            "due_on": "2027-05-01",
        },
        invalid="met",
        valid="acknowledged",
        duplicate=True,
    )


def test_controlled_goods_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "controlled_goods",
        {
            "code": "CG-220",
            "description": "5-axis CNC milling centre",
            "control_code": "2B001",
            "quantity": 2,
            "gross_grams": 8400000,
            "value_cents": 24250000,
        },
        invalid="held",
        valid="classified",
        duplicate=True,
    )


def test_end_use_statement_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "end_use_statement",
        {
            "reference": "EUS-540",
            "stated_use": "Civilian automotive component machining",
            "signed_on": "2027-01-28",
            "signatory": "K. Weber",
        },
        invalid="verified",
        valid="received",
        duplicate=True,
    )


def test_screening_override_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "screening_override",
        {
            "reference": "OVR-119",
            "party_name": "Weber Maschinen GmbH",
            "list_name": "Consolidated screening list",
            "reason": "Name match only; registration number differs",
            "approved_by": "Compliance lead",
            "expires_on": "2027-04-30",
            "matches_count": 1,
        },
        invalid="expired",
        valid="approved",
        duplicate=True,
    )


def test_restricted_party_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "restricted_party_record",
        {
            "code": "RP-6630",
            "party_name": "Example Trading FZE",
            "country": "AE",
            "list_source": "entity_list",
            "listed_on": "2026-11-02",
            "aliases_count": 3,
        },
        invalid="delisted",
        valid="under_review",
        duplicate=True,
    )


def test_control_classification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "control_classification",
        {
            "code": "CLS-2B001-A",
            "classification_code": "2B001.a",
            "regime": "wassenaar",
            "classified_on": "2027-01-22",
            "review_fee_cents": 35000,
        },
        invalid="challenged",
        valid="classified",
        duplicate=True,
    )


def test_export_licence_position_report(engine: Engine) -> None:
    make(
        engine,
        "export_licence",
        licence_kind="individual",
        value_cap_cents=48_500_000,
        quantity_cap=4,
    )
    granted = make(
        engine,
        "export_licence",
        licence_kind="general",
        value_cap_cents=10_000_000,
        quantity_cap=100,
    )
    for target in ("under_review", "granted"):
        engine.transition(ACTOR, "export_licence", granted["id"], target)
    assert export_licence_position(engine, ACTOR) == {
        "licences_by_state": {"applied": 1, "granted": 1},
        "licences_by_kind": {"individual": 1, "general": 1},
        "caps": {"value_cap_cents": 58_500_000, "quantity_cap": 104},
    }


def test_controlled_goods_exposure_report(engine: Engine) -> None:
    identified = make(engine, "controlled_goods", value_cents=24_250_000)
    held = make(engine, "controlled_goods", value_cents=7_500_000)
    for target in ("classified", "held"):
        engine.transition(ACTOR, "controlled_goods", held["id"], target)
    make(
        engine,
        "control_classification",
        controlled_goods=identified["id"],
        regime="wassenaar",
    )
    assert controlled_goods_exposure(engine, ACTOR) == {
        "goods_by_state": {"identified": 1, "held": 1},
        "value_by_state_cents": {"identified": 24_250_000, "held": 7_500_000},
        "classifications_by_regime": {"wassenaar": 1},
    }


def test_screening_overrides_report(engine: Engine) -> None:
    make(engine, "screening_override")
    make(engine, "restricted_party_record", list_source="entity_list")
    make(engine, "restricted_party_record", list_source="sanctions")
    licence = make(engine, "export_licence")
    make(
        engine,
        "licence_condition",
        export_licence=licence["id"],
        condition_kind="reporting",
    )
    assert screening_overrides(engine, ACTOR) == {
        "overrides_by_state": {"requested": 1},
        "restricted_by_source": {"entity_list": 1, "sanctions": 1},
        "conditions_by_kind": {"reporting": 1},
    }
