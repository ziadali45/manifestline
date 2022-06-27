"""Outcome tests for the compliance catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_screening_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "screening_check",
        {
            "party_name": "screening_check party_name",
            "checked_on": "2027-04-01",
            "list_name": "screening_check list_name",
            "result_notes": "screening_check result_notes",
        },
        invalid="pending",
        valid="clear",
    )


def test_sanction_hit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sanction_hit",
        {
            "matched_name": "sanction_hit matched_name",
            "score_bp": 174,
            "reviewed_by": "sanction_hit reviewed_by",
        },
        invalid="false_positive",
        valid="confirmed",
    )


def test_restricted_party_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "restricted_party",
        {
            "name": "restricted_party name",
            "country": "restricted_party country",
            "reason": "restricted_party reason",
            "listed_on": "2027-04-03",
        },
        invalid="active",
        valid="removed",
    )


def test_export_control_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "export_control",
        {
            "control_code": "export_control control_code",
            "assessed_on": "2027-04-04",
            "assessor": "export_control assessor",
        },
        invalid="exempt",
        valid="licensed",
    )


def test_dangerous_goods_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dangerous_goods",
        {
            "un_number": "dangerous_goods un_number",
            "hazard_class": "dangerous_goods hazard_class",
            "packing_group": "i",
            "net_grams": 7065,
        },
        invalid="rejected",
        valid="approved",
    )


def test_dg_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dg_declaration",
        {"signed_by": "dg_declaration signed_by", "signed_on": "2027-04-06"},
        invalid="accepted",
        valid="signed",
    )


def test_compliance_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_case",
        {
            "subject": "compliance_case subject",
            "kind": "sanctions",
            "opened_on": "2027-04-07",
            "owner": "compliance_case owner",
        },
        invalid="closed",
        valid="investigating",
    )


def test_compliance_finding_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_finding",
        {"finding": "compliance_finding finding", "severity": "low", "due_on": "2027-04-08"},
        invalid="accepted_risk",
        valid="remediated",
    )
