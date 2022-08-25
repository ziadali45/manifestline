"""Outcome tests for the tariff_classification catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_tariff_classification import REGISTRY


def test_hs_classification_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "hs_classification_case",
        {
            "reference": "HSC-100",
            "product_description": "roasted coffee beans",
            "proposed_hs_code": "0901.21",
            "chapter": 9,
            "duty_bp": 500,
            "customs_value_cents": 1000000,
            "requested_on": "2027-03-01",
        },
        invalid="classified",
        valid="under_review",
        duplicate=True,
    )


def test_binding_tariff_ruling_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "binding_tariff_ruling",
        {
            "reference": "BTR-21",
            "ruling_code": "EG-BTI-2027-021",
            "authority": "Customs Authority",
            "duty_bp": 500,
            "covered_lines": 4,
            "fee_cents": 35000,
            "valid_from": "2027-04-01",
            "valid_until": "2030-03-31",
        },
        invalid="issued",
        valid="pending_authority",
        duplicate=True,
    )


def test_classification_opinion_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "classification_opinion",
        {
            "reference": "OPN-8",
            "adviser": "Broker Co",
            "opinion_kind": "broker",
            "confidence_bp": 9000,
            "fee_cents": 25000,
            "issued_on": "2027-03-05",
        },
        invalid="issued",
        valid="drafting",
        duplicate=True,
    )


def test_tariff_line_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_line_assessment",
        {
            "reference": "TLA-31",
            "hs_code": "0901.21",
            "description": "roasted coffee, not decaffeinated",
            "quantity": 500,
            "unit_value_cents": 2000,
            "duty_bp": 500,
            "assessed_duty_cents": 50000,
        },
        invalid="finalised",
        valid="assessed",
        duplicate=True,
    )


def test_duty_relief_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "duty_relief_claim",
        {
            "reference": "DRC-14",
            "relief_kind": "preference",
            "claimed_cents": 45000,
            "approved_cents": 40000,
            "claimed_on": "2027-03-08",
        },
        invalid="approved",
        valid="submitted",
        duplicate=True,
    )


def test_classification_appeal_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "classification_appeal",
        {
            "reference": "APP-6",
            "grounds": "heading",
            "disputed_duty_cents": 60000,
            "filed_on": "2027-03-10",
            "hearing_on": "2027-05-12",
        },
        invalid="hearing",
        valid="filed",
        duplicate=True,
    )


def test_commodity_code_mapping_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "commodity_code_mapping",
        {
            "code": "MAP-COFFEE-01",
            "internal_sku": "SKU-881",
            "hs_code": "0901.21",
            "description": "roasted coffee beans 1 kg",
            "duty_bp": 500,
            "review_cents": 12000,
            "effective_from": "2027-01-01",
        },
        invalid="under_review",
        valid="active",
        duplicate=True,
    )


def test_tariff_schedule_update_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "tariff_schedule_update",
        {
            "reference": "TSU-2027-01",
            "jurisdiction": "EG",
            "schedule_kind": "mfn",
            "lines_changed": 120,
            "implementation_cents": 80000,
            "effective_on": "2027-07-01",
        },
        invalid="adopted",
        valid="reviewing",
        duplicate=True,
    )


def test_tariff_classification_reports_exact(engine: Engine) -> None:
    case = make(
        engine,
        "hs_classification_case",
        reference="HSC-R1",
        product_description="roasted coffee beans",
        proposed_hs_code="0901.21",
        customs_value_cents=1000000,
    )
    other = make(
        engine,
        "hs_classification_case",
        reference="HSC-R2",
        product_description="green tea",
        proposed_hs_code="0902.10",
        customs_value_cents=500000,
    )
    engine.transition(ACTOR, "hs_classification_case", other["id"], "under_review")
    ruling = make(
        engine,
        "binding_tariff_ruling",
        hs_classification_case=case["id"],
        reference="BTR-R1",
        ruling_code="EG-BTI-2027-021",
        authority="Customs Authority",
        covered_lines=4,
        fee_cents=35000,
    )
    engine.transition(ACTOR, "binding_tariff_ruling", ruling["id"], "pending_authority")
    engine.transition(ACTOR, "binding_tariff_ruling", ruling["id"], "issued")
    make(
        engine,
        "classification_appeal",
        hs_classification_case=case["id"],
        reference="APP-R1",
        grounds="heading",
        disputed_duty_cents=60000,
    )
    line = make(
        engine,
        "tariff_line_assessment",
        hs_classification_case=case["id"],
        reference="TLA-R1",
        hs_code="0901.21",
        description="roasted coffee",
        assessed_duty_cents=50000,
    )
    engine.transition(ACTOR, "tariff_line_assessment", line["id"], "assessed")
    make(
        engine,
        "tariff_line_assessment",
        hs_classification_case=case["id"],
        reference="TLA-R2",
        hs_code="0901.21",
        description="roasted coffee",
        assessed_duty_cents=20000,
    )
    disputed = make(
        engine,
        "tariff_line_assessment",
        hs_classification_case=case["id"],
        reference="TLA-R3",
        hs_code="0902.10",
        description="green tea",
        assessed_duty_cents=99900,
    )
    engine.transition(ACTOR, "tariff_line_assessment", disputed["id"], "assessed")
    engine.transition(ACTOR, "tariff_line_assessment", disputed["id"], "disputed")
    relief = make(
        engine,
        "duty_relief_claim",
        tariff_line_assessment=line["id"],
        reference="DRC-R1",
        relief_kind="preference",
        claimed_cents=45000,
        approved_cents=40000,
    )
    engine.transition(ACTOR, "duty_relief_claim", relief["id"], "submitted")
    engine.transition(ACTOR, "duty_relief_claim", relief["id"], "approved")
    opinion = make(
        engine,
        "classification_opinion",
        hs_classification_case=case["id"],
        reference="OPN-R1",
        adviser="Broker Co",
        opinion_kind="broker",
        fee_cents=25000,
    )
    engine.transition(ACTOR, "classification_opinion", opinion["id"], "drafting")
    engine.transition(ACTOR, "classification_opinion", opinion["id"], "issued")
    schedule = make(
        engine,
        "tariff_schedule_update",
        reference="TSU-R1",
        jurisdiction="EG",
        schedule_kind="mfn",
        lines_changed=120,
        implementation_cents=80000,
    )
    engine.transition(ACTOR, "tariff_schedule_update", schedule["id"], "reviewing")
    engine.transition(ACTOR, "tariff_schedule_update", schedule["id"], "adopted")
    assert REGISTRY["tariff-classification-pipeline"](engine, ACTOR) == {
        "cases_by_state": {"draft": 1, "under_review": 1},
        "rulings_by_state": {"issued": 1},
        "appeals_by_grounds": {"heading": 1},
    }
    assert REGISTRY["tariff-duty-assessed"](engine, ACTOR) == {
        "assessed_duty_cents_by_hs_code": {"0901.21": 70000},
        "relief_totals": {"claimed_cents": 45000, "approved_cents": 40000},
        "case_customs_value": 1500000,
        "case_customs_value_known": 2,
    }
    assert REGISTRY["tariff-rulings-and-schedules"](engine, ACTOR) == {
        "opinion_fees_cents_by_kind": {"broker": 25000},
        "issued_ruling_totals": {"fee_cents": 35000, "covered_lines": 4},
        "schedule_totals": {"lines_changed": 120, "implementation_cents": 80000},
    }
