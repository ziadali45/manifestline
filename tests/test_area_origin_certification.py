"""Outcome tests for the origin_certification catalogue area."""

from conftest import ACTOR, assert_behaviour, make
from manifestline.engine import Engine
from manifestline.reports_origin_certification import REGISTRY


def test_origin_certificate_application_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "origin_certificate_application",
        {
            "reference": "OCA-100",
            "exporter_name": "Acme Exports",
            "destination_country": "DE",
            "goods_description": "cotton t-shirts",
            "certificate_kind": "preferential",
            "invoice_value_cents": 2400000,
            "applied_on": "2027-03-01",
        },
        invalid="approved",
        valid="submitted",
        duplicate=True,
    )


def test_preferential_origin_claim_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "preferential_origin_claim",
        {
            "reference": "POC-21",
            "agreement_code": "EU-EG",
            "origin_criterion": "value_added",
            "local_content_bp": 6200,
            "duty_saved_cents": 120000,
            "claimed_on": "2027-03-03",
        },
        invalid="accepted",
        valid="evidenced",
        duplicate=True,
    )


def test_supplier_origin_declaration_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "supplier_origin_declaration",
        {
            "code": "SOD-EG-441",
            "supplier_name": "Nile Textiles",
            "product_code": "FAB-COT-180",
            "declaration_kind": "long_term",
            "admin_cents": 9000,
            "valid_from": "2027-01-01",
            "valid_until": "2027-12-31",
        },
        invalid="verified",
        valid="received",
        duplicate=True,
    )


def test_origin_verification_visit_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "origin_verification_visit",
        {
            "reference": "OVV-9",
            "factory_name": "Nile Textiles Plant",
            "inspector": "S. Nasser",
            "visited_on": "2027-03-06",
            "findings_count": 2,
            "travel_cents": 65000,
        },
        invalid="reported",
        valid="conducted",
        duplicate=True,
    )


def test_origin_certificate_issuance_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "origin_certificate_issuance",
        {
            "number": "COO-EG-88120",
            "issuing_chamber": "Alexandria Chamber",
            "issued_on": "2027-03-07",
            "copies": 3,
            "fee_cents": 4500,
        },
        invalid="dispatched",
        valid="issued",
        duplicate=True,
    )


def test_origin_audit_case_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "origin_audit_case",
        {
            "reference": "OAC-4",
            "audit_kind": "customs",
            "exposure_cents": 180000,
            "documents_count": 17,
            "opened_on": "2027-03-09",
        },
        invalid="responded",
        valid="evidence_gathering",
        duplicate=True,
    )


def test_rules_of_origin_assessment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "rules_of_origin_assessment",
        {
            "reference": "ROO-12",
            "product_code": "TSHIRT-COT-M",
            "ex_works_price_cents": 2000000,
            "non_originating_cents": 700000,
            "value_added_bp": 6500,
            "assessed_on": "2027-03-02",
        },
        invalid="reviewed",
        valid="calculated",
        duplicate=True,
    )


def test_origin_certificate_amendment_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "origin_certificate_amendment",
        {
            "reference": "OAM-3",
            "field_name": "consignee_name",
            "old_value": "Buyer GmbH",
            "new_value": "Buyer Holding GmbH",
            "copies_reissued": 3,
            "amendment_fee_cents": 1500,
            "requested_on": "2027-03-11",
        },
        invalid="reissued",
        valid="approved",
        duplicate=True,
    )


def test_origin_certification_reports_exact(engine: Engine) -> None:
    app = make(
        engine,
        "origin_certificate_application",
        reference="OCA-R1",
        exporter_name="Acme Exports",
        destination_country="DE",
        goods_description="cotton t-shirts",
        certificate_kind="preferential",
        invoice_value_cents=2400000,
    )
    other = make(
        engine,
        "origin_certificate_application",
        reference="OCA-R2",
        exporter_name="Acme Exports",
        destination_country="NL",
        goods_description="cotton hoodies",
        certificate_kind="eur1",
        invoice_value_cents=900000,
    )
    engine.transition(ACTOR, "origin_certificate_application", other["id"], "submitted")
    issuance = make(
        engine,
        "origin_certificate_issuance",
        origin_certificate_application=app["id"],
        number="COO-R1",
        issuing_chamber="Alexandria Chamber",
        copies=3,
        fee_cents=4500,
    )
    engine.transition(ACTOR, "origin_certificate_issuance", issuance["id"], "issued")
    make(
        engine,
        "origin_audit_case",
        origin_certificate_application=app["id"],
        reference="OAC-R1",
        audit_kind="customs",
        exposure_cents=180000,
    )
    claim = make(
        engine,
        "preferential_origin_claim",
        origin_certificate_application=app["id"],
        reference="POC-R1",
        agreement_code="EU-EG",
        origin_criterion="value_added",
        duty_saved_cents=120000,
    )
    engine.transition(ACTOR, "preferential_origin_claim", claim["id"], "evidenced")
    engine.transition(ACTOR, "preferential_origin_claim", claim["id"], "accepted")
    make(
        engine,
        "preferential_origin_claim",
        origin_certificate_application=app["id"],
        reference="POC-R2",
        agreement_code="EU-EG",
        origin_criterion="wholly_obtained",
        duty_saved_cents=30000,
    )
    rejected = make(
        engine,
        "preferential_origin_claim",
        origin_certificate_application=app["id"],
        reference="POC-R3",
        agreement_code="GAFTA",
        origin_criterion="change_of_heading",
        duty_saved_cents=99900,
    )
    engine.transition(ACTOR, "preferential_origin_claim", rejected["id"], "evidenced")
    engine.transition(ACTOR, "preferential_origin_claim", rejected["id"], "rejected")
    assessment = make(
        engine,
        "rules_of_origin_assessment",
        origin_certificate_application=app["id"],
        reference="ROO-R1",
        product_code="TSHIRT-COT-M",
        ex_works_price_cents=2000000,
        non_originating_cents=700000,
    )
    engine.transition(ACTOR, "rules_of_origin_assessment", assessment["id"], "calculated")
    engine.transition(ACTOR, "rules_of_origin_assessment", assessment["id"], "reviewed")
    visit = make(
        engine,
        "origin_verification_visit",
        origin_certificate_application=app["id"],
        reference="OVV-R1",
        factory_name="Nile Textiles Plant",
        inspector="S. Nasser",
        travel_cents=65000,
    )
    engine.transition(ACTOR, "origin_verification_visit", visit["id"], "conducted")
    cancelled = make(
        engine,
        "origin_verification_visit",
        origin_certificate_application=app["id"],
        reference="OVV-R2",
        factory_name="Nile Textiles Plant",
        inspector="S. Nasser",
        travel_cents=11100,
    )
    engine.transition(ACTOR, "origin_verification_visit", cancelled["id"], "cancelled")
    amendment = make(
        engine,
        "origin_certificate_amendment",
        origin_certificate_issuance=issuance["id"],
        reference="OAM-R1",
        field_name="consignee_name",
        new_value="Buyer Holding GmbH",
        copies_reissued=3,
        amendment_fee_cents=1500,
    )
    engine.transition(ACTOR, "origin_certificate_amendment", amendment["id"], "approved")
    engine.transition(ACTOR, "origin_certificate_amendment", amendment["id"], "reissued")
    assert REGISTRY["origin-certification-pipeline"](engine, ACTOR) == {
        "applications_by_state": {"draft": 1, "submitted": 1},
        "issuances_by_state": {"issued": 1},
        "audits_by_kind": {"customs": 1},
    }
    assert REGISTRY["origin-preference-value"](engine, ACTOR) == {
        "claims_by_criterion": {
            "value_added": 1,
            "wholly_obtained": 1,
            "change_of_heading": 1,
        },
        "duty_saved_cents_by_agreement": {"EU-EG": 150000},
        "assessment_totals": {
            "ex_works_price_cents": 2000000,
            "non_originating_cents": 700000,
        },
    }
    assert REGISTRY["origin-verification-costs"](engine, ACTOR) == {
        "visit_travel_cents_by_factory": {"Nile Textiles Plant": 65000},
        "reissued_amendment_totals": {"amendment_fee_cents": 1500, "copies_reissued": 3},
        "audit_exposure": 180000,
        "audit_exposure_known": 1,
    }
