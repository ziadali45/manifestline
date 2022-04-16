"""Outcome tests for the electronic_bl catalogue area."""

import pytest

from conftest import ACTOR, make
from manifestline import reports_electronic_bl
from manifestline.engine import Engine
from manifestline.errors import DomainError


def _refused(engine: Engine, entity: str, record_id: str, target: str) -> None:
    with pytest.raises(DomainError) as caught:
        engine.transition(ACTOR, entity, record_id, target)
    assert caught.value.code == "invalid_transition"


def test_ebl_record_transferred_then_surrendered(engine: Engine) -> None:
    record = make(
        engine,
        "ebl_record",
        number="EBL-9001",
        platform_code="WAVE",
        issue_place="EGALY",
        issued_on="2027-01-20",
        freight_cents=240_000,
        originals_count=1,
    )
    assert record["originals_count"] == 1
    _refused(engine, "ebl_record", record["id"], "surrendered")
    engine.transition(ACTOR, "ebl_record", record["id"], "issued")
    engine.transition(ACTOR, "ebl_record", record["id"], "transferred")
    surrendered = engine.transition(ACTOR, "ebl_record", record["id"], "surrendered")
    assert surrendered["freight_cents"] == 240_000
    with pytest.raises(DomainError) as caught:
        make(engine, "ebl_record", number="EBL-9001")
    assert caught.value.code == "unique_violation"


def test_ebl_transfer_bank_pledge_completes(engine: Engine) -> None:
    transfer = make(
        engine,
        "ebl_transfer",
        reference="TRF-1",
        from_holder="Acme Exports",
        to_holder="Trade Bank",
        transfer_kind="bank_pledge",
        fee_cents=2_500,
    )
    _refused(engine, "ebl_transfer", transfer["id"], "accepted")
    engine.transition(ACTOR, "ebl_transfer", transfer["id"], "endorsed")
    engine.transition(ACTOR, "ebl_transfer", transfer["id"], "accepted")
    completed = engine.transition(ACTOR, "ebl_transfer", transfer["id"], "completed")
    assert completed["to_holder"] == "Trade Bank"
    with pytest.raises(DomainError):
        make(engine, "ebl_transfer", reference="TRF-1")


def test_ebl_surrender_telex_release_verified(engine: Engine) -> None:
    surrender = make(
        engine,
        "ebl_surrender",
        reference="SUR-1",
        surrender_place="DEHAM",
        delivery_agent="Hamburg Agent",
        surrender_fee_cents=4_000,
        telex_release=True,
    )
    assert surrender["telex_release"] == 1
    _refused(engine, "ebl_surrender", surrender["id"], "surrendered")
    engine.transition(ACTOR, "ebl_surrender", surrender["id"], "verified")
    done = engine.transition(ACTOR, "ebl_surrender", surrender["id"], "surrendered")
    assert done["surrender_place"] == "DEHAM"
    with pytest.raises(DomainError):
        make(engine, "ebl_surrender", reference="SUR-1")


def test_platform_enrolment_suspends_and_reactivates(engine: Engine) -> None:
    enrolment = make(
        engine,
        "platform_enrolment",
        code="ENR-BANK-1",
        platform_code="WAVE",
        party_name="Trade Bank",
        party_kind="bank",
        annual_fee_cents=120_000,
        seats_count=6,
    )
    _refused(engine, "platform_enrolment", enrolment["id"], "active")
    engine.transition(ACTOR, "platform_enrolment", enrolment["id"], "identity_checked")
    engine.transition(ACTOR, "platform_enrolment", enrolment["id"], "active")
    engine.transition(ACTOR, "platform_enrolment", enrolment["id"], "suspended")
    back = engine.transition(ACTOR, "platform_enrolment", enrolment["id"], "active")
    assert back["seats_count"] == 6
    with pytest.raises(DomainError):
        make(engine, "platform_enrolment", code="ENR-BANK-1")


def test_digital_signature_revoked_after_verification(engine: Engine) -> None:
    signature = make(
        engine,
        "digital_signature",
        reference="SIG-1",
        signer_name="Carrier Agent",
        signer_role="carrier_agent",
        certificate_ref="CERT-77",
        signature_count=1,
    )
    _refused(engine, "digital_signature", signature["id"], "verified")
    engine.transition(ACTOR, "digital_signature", signature["id"], "signed")
    engine.transition(ACTOR, "digital_signature", signature["id"], "verified")
    revoked = engine.transition(ACTOR, "digital_signature", signature["id"], "revoked")
    assert revoked["certificate_ref"] == "CERT-77"
    with pytest.raises(DomainError):
        make(engine, "digital_signature", reference="SIG-1")


def test_ebl_amendment_applied_after_approval(engine: Engine) -> None:
    amendment = make(
        engine,
        "ebl_amendment",
        reference="AMD-1",
        field_name="consignee_name",
        old_value="Buyer GmbH",
        new_value="Buyer Holding GmbH",
        amendment_fee_cents=6_000,
    )
    _refused(engine, "ebl_amendment", amendment["id"], "applied")
    engine.transition(ACTOR, "ebl_amendment", amendment["id"], "approved")
    applied = engine.transition(ACTOR, "ebl_amendment", amendment["id"], "applied")
    assert applied["new_value"] == "Buyer Holding GmbH"
    with pytest.raises(DomainError):
        make(engine, "ebl_amendment", reference="AMD-1")


def test_title_holder_pledge_released_to_current(engine: Engine) -> None:
    holder = make(
        engine,
        "title_holder",
        code="HLD-BANK",
        holder_name="Trade Bank",
        holder_kind="bank",
        share_bp=10_000,
    )
    assert holder["share_bp"] == 10_000
    engine.transition(ACTOR, "title_holder", holder["id"], "pledged")
    back = engine.transition(ACTOR, "title_holder", holder["id"], "current")
    assert back["state"] == "current"
    _refused(engine, "title_holder", holder["id"], "current")
    with pytest.raises(DomainError):
        make(engine, "title_holder", code="HLD-BANK")


def test_ebl_audit_event_flagged_then_cleared(engine: Engine) -> None:
    event = make(
        engine,
        "ebl_audit_event",
        reference="AUD-1",
        event_kind="access",
        actor_name="ops.user",
        occurred_on="2027-01-21",
        severity="high",
        detail="download from new device",
    )
    _refused(engine, "ebl_audit_event", event["id"], "cleared")
    engine.transition(ACTOR, "ebl_audit_event", event["id"], "flagged")
    cleared = engine.transition(ACTOR, "ebl_audit_event", event["id"], "cleared")
    assert cleared["severity"] == "high"
    with pytest.raises(DomainError):
        make(engine, "ebl_audit_event", reference="AUD-1")


def test_ebl_issuance_report_excludes_void_freight_by_platform(engine: Engine) -> None:
    make(engine, "ebl_record", platform_code="WAVE", freight_cents=240_000)
    make(engine, "ebl_record", platform_code="WAVE", freight_cents=60_000)
    voided = make(engine, "ebl_record", platform_code="ESS", freight_cents=99_000)
    engine.transition(ACTOR, "ebl_record", voided["id"], "void")
    result = reports_electronic_bl.ebl_issuance(engine, ACTOR)
    assert result["records_by_state"] == {"draft": 2, "void": 1}
    assert result["freight_by_platform_cents"] == {"WAVE": 300_000}
    # money_totals covers every record, including the voided one.
    assert result["freight_cents"] == 399_000
    assert result["freight_known"] == 3
    assert result["freight_total"] == "3990.00"


def test_ebl_transfers_report_surrender_fees(engine: Engine) -> None:
    make(engine, "ebl_transfer", transfer_kind="to_order")
    make(engine, "ebl_transfer", transfer_kind="bank_pledge")
    surrendered = make(engine, "ebl_surrender", surrender_fee_cents=4_000)
    make(engine, "ebl_surrender", surrender_fee_cents=9_000)
    engine.transition(ACTOR, "ebl_surrender", surrendered["id"], "verified")
    engine.transition(ACTOR, "ebl_surrender", surrendered["id"], "surrendered")
    result = reports_electronic_bl.ebl_transfers(engine, ACTOR)
    assert result["transfers_by_kind"] == {"to_order": 1, "bank_pledge": 1}
    assert result["surrenders_by_state"] == {"requested": 1, "surrendered": 1}
    assert result["surrender_fees_cents"] == 4_000


def test_ebl_platform_report_active_fees_only(engine: Engine) -> None:
    bank = make(engine, "platform_enrolment", party_kind="bank", annual_fee_cents=120_000)
    make(engine, "platform_enrolment", party_kind="shipper", annual_fee_cents=50_000)
    engine.transition(ACTOR, "platform_enrolment", bank["id"], "identity_checked")
    engine.transition(ACTOR, "platform_enrolment", bank["id"], "active")
    make(engine, "digital_signature")
    make(engine, "ebl_audit_event", severity="high")
    make(engine, "ebl_audit_event", severity="low")
    result = reports_electronic_bl.ebl_platform(engine, ACTOR)
    assert result["enrolments_by_party_kind"] == {"bank": 1, "shipper": 1}
    assert result["annual_fees_by_party_kind_cents"] == {"bank": 120_000}
    assert result["signatures_by_state"] == {"pending": 1}
    assert result["audit_events_by_severity"] == {"high": 1, "low": 1}
