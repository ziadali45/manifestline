"""Outcome tests for the compliance catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_screening_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "screening_check",
        "pending",
        "clear",
        party_name="screening_check party_name",
        checked_on="2027-04-01",
        list_name="screening_check list_name",
        result_notes="screening_check result_notes",
    )


def test_sanction_hit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sanction_hit",
        "false_positive",
        "confirmed",
        matched_name="sanction_hit matched_name",
        score_bp=174,
        reviewed_by="sanction_hit reviewed_by",
    )


def test_restricted_party_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "restricted_party",
        "active",
        "removed",
        name="restricted_party name",
        country="restricted_party country",
        reason="restricted_party reason",
        listed_on="2027-04-03",
    )


def test_export_control_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "export_control",
        "exempt",
        "licensed",
        control_code="export_control control_code",
        assessed_on="2027-04-04",
        assessor="export_control assessor",
    )


def test_dangerous_goods_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dangerous_goods",
        "rejected",
        "approved",
        un_number="dangerous_goods un_number",
        hazard_class="dangerous_goods hazard_class",
        packing_group="i",
        net_grams=7065,
    )


def test_dg_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dg_declaration",
        "accepted",
        "signed",
        signed_by="dg_declaration signed_by",
        signed_on="2027-04-06",
    )


def test_compliance_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_case",
        "closed",
        "investigating",
        subject="compliance_case subject",
        kind="sanctions",
        opened_on="2027-04-07",
        owner="compliance_case owner",
    )


def test_compliance_finding_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_finding",
        "accepted_risk",
        "remediated",
        finding="compliance_finding finding",
        severity="low",
        due_on="2027-04-08",
    )
