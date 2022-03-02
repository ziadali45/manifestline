"""Outcome tests for the export controls catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline.engine import Engine
from manifestline.errors import DomainError
from manifestline.reports_export_controls import (
    controlled_goods_exposure,
    export_licence_position,
    screening_overrides,
)


def test_licence_application_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "licence_application",
        reference="APP-771",
        applicant="Nile Precision Industries",
        goods_description="CNC milling centres, 5-axis",
        value_cents=48500000,
        submitted_on="2027-01-18",
        authority="Export Control Authority",
    )
    assert row["state"] == "draft"
    assert row["reference"] == "APP-771"
    assert row["applicant"] == "Nile Precision Industries"
    assert row["goods_description"] == "CNC milling centres, 5-axis"
    assert row["value_cents"] == 48500000
    assert row["submitted_on"] == "2027-01-18"
    assert row["authority"] == "Export Control Authority"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "licence_application", row["id"], "queried")
    moved = engine.transition(ACTOR, "licence_application", row["id"], "submitted")
    assert moved["state"] == "submitted"
    with pytest.raises(DomainError):
        make(
            engine,
            "licence_application",
            reference="APP-771",
            applicant="Nile Precision Industries",
            goods_description="CNC milling centres, 5-axis",
            value_cents=48500000,
            submitted_on="2027-01-18",
            authority="Export Control Authority",
        )


def test_export_licence_behaviour(engine: Engine) -> None:
    licence_application = make(engine, "licence_application")
    row = make(
        engine,
        "export_licence",
        number="EL-2027-0031",
        licence_application=licence_application["id"],
        destination_country="DE",
        licence_kind="individual",
        value_cap_cents=48500000,
        quantity_cap=4,
        valid_from="2027-02-01",
        valid_to="2027-08-31",
    )
    assert row["state"] == "applied"
    assert row["number"] == "EL-2027-0031"
    assert row["licence_application"] == licence_application["id"]
    assert row["destination_country"] == "DE"
    assert row["licence_kind"] == "individual"
    assert row["value_cap_cents"] == 48500000
    assert row["quantity_cap"] == 4
    assert row["valid_from"] == "2027-02-01"
    assert row["valid_to"] == "2027-08-31"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "export_licence", row["id"], "granted")
    moved = engine.transition(ACTOR, "export_licence", row["id"], "under_review")
    assert moved["state"] == "under_review"
    with pytest.raises(DomainError):
        make(
            engine,
            "export_licence",
            number="EL-2027-0031",
            licence_application=licence_application["id"],
            destination_country="DE",
            licence_kind="individual",
            value_cap_cents=48500000,
            quantity_cap=4,
            valid_from="2027-02-01",
            valid_to="2027-08-31",
        )


def test_licence_condition_behaviour(engine: Engine) -> None:
    export_licence = make(engine, "export_licence")
    row = make(
        engine,
        "licence_condition",
        code="EL31-C1",
        export_licence=export_licence["id"],
        condition_kind="reporting",
        description="Quarterly end-use reports to the authority",
        due_on="2027-05-01",
    )
    assert row["state"] == "imposed"
    assert row["code"] == "EL31-C1"
    assert row["export_licence"] == export_licence["id"]
    assert row["condition_kind"] == "reporting"
    assert row["description"] == "Quarterly end-use reports to the authority"
    assert row["due_on"] == "2027-05-01"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "licence_condition", row["id"], "met")
    moved = engine.transition(ACTOR, "licence_condition", row["id"], "acknowledged")
    assert moved["state"] == "acknowledged"
    with pytest.raises(DomainError):
        make(
            engine,
            "licence_condition",
            code="EL31-C1",
            export_licence=export_licence["id"],
            condition_kind="reporting",
            description="Quarterly end-use reports to the authority",
            due_on="2027-05-01",
        )


def test_controlled_goods_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "controlled_goods",
        code="CG-220",
        description="5-axis CNC milling centre",
        control_code="2B001",
        quantity=2,
        gross_grams=8400000,
        value_cents=24250000,
    )
    assert row["state"] == "identified"
    assert row["code"] == "CG-220"
    assert row["description"] == "5-axis CNC milling centre"
    assert row["control_code"] == "2B001"
    assert row["quantity"] == 2
    assert row["gross_grams"] == 8400000
    assert row["value_cents"] == 24250000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "controlled_goods", row["id"], "held")
    moved = engine.transition(ACTOR, "controlled_goods", row["id"], "classified")
    assert moved["state"] == "classified"
    with pytest.raises(DomainError):
        make(
            engine,
            "controlled_goods",
            code="CG-220",
            description="5-axis CNC milling centre",
            control_code="2B001",
            quantity=2,
            gross_grams=8400000,
            value_cents=24250000,
        )


def test_end_use_statement_behaviour(engine: Engine) -> None:
    export_licence = make(engine, "export_licence")
    row = make(
        engine,
        "end_use_statement",
        reference="EUS-540",
        export_licence=export_licence["id"],
        stated_use="Civilian automotive component machining",
        signed_on="2027-01-28",
        signatory="K. Weber",
    )
    assert row["state"] == "requested"
    assert row["reference"] == "EUS-540"
    assert row["export_licence"] == export_licence["id"]
    assert row["stated_use"] == "Civilian automotive component machining"
    assert row["signed_on"] == "2027-01-28"
    assert row["signatory"] == "K. Weber"
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "end_use_statement", row["id"], "verified")
    moved = engine.transition(ACTOR, "end_use_statement", row["id"], "received")
    assert moved["state"] == "received"
    with pytest.raises(DomainError):
        make(
            engine,
            "end_use_statement",
            reference="EUS-540",
            export_licence=export_licence["id"],
            stated_use="Civilian automotive component machining",
            signed_on="2027-01-28",
            signatory="K. Weber",
        )


def test_screening_override_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "screening_override",
        reference="OVR-119",
        party_name="Weber Maschinen GmbH",
        list_name="Consolidated screening list",
        reason="Name match only; registration number differs",
        approved_by="Compliance lead",
        expires_on="2027-04-30",
        matches_count=1,
    )
    assert row["state"] == "requested"
    assert row["reference"] == "OVR-119"
    assert row["party_name"] == "Weber Maschinen GmbH"
    assert row["list_name"] == "Consolidated screening list"
    assert row["reason"] == "Name match only; registration number differs"
    assert row["approved_by"] == "Compliance lead"
    assert row["expires_on"] == "2027-04-30"
    assert row["matches_count"] == 1
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "screening_override", row["id"], "expired")
    moved = engine.transition(ACTOR, "screening_override", row["id"], "approved")
    assert moved["state"] == "approved"
    with pytest.raises(DomainError):
        make(
            engine,
            "screening_override",
            reference="OVR-119",
            party_name="Weber Maschinen GmbH",
            list_name="Consolidated screening list",
            reason="Name match only; registration number differs",
            approved_by="Compliance lead",
            expires_on="2027-04-30",
            matches_count=1,
        )


def test_restricted_party_record_behaviour(engine: Engine) -> None:
    row = make(
        engine,
        "restricted_party_record",
        code="RP-6630",
        party_name="Example Trading FZE",
        country="AE",
        list_source="entity_list",
        listed_on="2026-11-02",
        aliases_count=3,
    )
    assert row["state"] == "listed"
    assert row["code"] == "RP-6630"
    assert row["party_name"] == "Example Trading FZE"
    assert row["country"] == "AE"
    assert row["list_source"] == "entity_list"
    assert row["listed_on"] == "2026-11-02"
    assert row["aliases_count"] == 3
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "restricted_party_record", row["id"], "delisted")
    moved = engine.transition(ACTOR, "restricted_party_record", row["id"], "under_review")
    assert moved["state"] == "under_review"
    with pytest.raises(DomainError):
        make(
            engine,
            "restricted_party_record",
            code="RP-6630",
            party_name="Example Trading FZE",
            country="AE",
            list_source="entity_list",
            listed_on="2026-11-02",
            aliases_count=3,
        )


def test_control_classification_behaviour(engine: Engine) -> None:
    controlled_goods = make(engine, "controlled_goods")
    row = make(
        engine,
        "control_classification",
        code="CLS-2B001-A",
        controlled_goods=controlled_goods["id"],
        classification_code="2B001.a",
        regime="wassenaar",
        classified_on="2027-01-22",
        review_fee_cents=35000,
    )
    assert row["state"] == "draft"
    assert row["code"] == "CLS-2B001-A"
    assert row["controlled_goods"] == controlled_goods["id"]
    assert row["classification_code"] == "2B001.a"
    assert row["regime"] == "wassenaar"
    assert row["classified_on"] == "2027-01-22"
    assert row["review_fee_cents"] == 35000
    with pytest.raises(DomainError):
        engine.transition(ACTOR, "control_classification", row["id"], "challenged")
    moved = engine.transition(ACTOR, "control_classification", row["id"], "classified")
    assert moved["state"] == "classified"
    with pytest.raises(DomainError):
        make(
            engine,
            "control_classification",
            code="CLS-2B001-A",
            controlled_goods=controlled_goods["id"],
            classification_code="2B001.a",
            regime="wassenaar",
            classified_on="2027-01-22",
            review_fee_cents=35000,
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
