"""Outcome tests for the compliance catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_screening_check_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "screening_check",
        {
            "party_name": "party_name value",
            "checked_on": "2027-04-01",
            "list_name": "list_name value",
            "result_notes": "result_notes value",
        },
        invalid="pending",
        valid="clear",
    )


def test_sanction_hit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "sanction_hit",
        {"matched_name": "matched_name value", "score_bp": 250, "reviewed_by": "reviewed_by value"},
        invalid="false_positive",
        valid="confirmed",
    )


def test_restricted_party_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "restricted_party",
        {
            "name": "name value",
            "country": "country value",
            "reason": "reason value",
            "listed_on": "2027-04-01",
        },
        invalid="active",
        valid="removed",
    )


def test_export_control_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "export_control",
        {
            "control_code": "control_code value",
            "assessed_on": "2027-04-01",
            "assessor": "assessor value",
        },
        invalid="exempt",
        valid="licensed",
    )


def test_dangerous_goods_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dangerous_goods",
        {
            "un_number": "un_number value",
            "hazard_class": "hazard_class value",
            "packing_group": "i",
            "net_grams": 5000,
        },
        invalid="rejected",
        valid="approved",
    )


def test_dg_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "dg_declaration",
        {"signed_by": "signed_by value", "signed_on": "2027-04-01"},
        invalid="accepted",
        valid="signed",
    )


def test_compliance_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_case",
        {
            "subject": "subject value",
            "kind": "sanctions",
            "opened_on": "2027-04-01",
            "owner": "owner value",
        },
        invalid="closed",
        valid="investigating",
    )


def test_compliance_finding_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "compliance_finding",
        {"finding": "finding value", "severity": "low", "due_on": "2027-04-01"},
        invalid="accepted_risk",
        valid="remediated",
    )
