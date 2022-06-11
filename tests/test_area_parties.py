"""Outcome tests for the parties catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_shipper_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipper",
        {
            "code": "SHIPPER-D1",
            "name": "shipper name",
            "country": "shipper country",
            "city": "shipper city",
            "email": "shipper@example.com",
            "credit_limit_cents": 113700,
            "payment_terms_days": 4,
            "tax_id": "shipper tax_id",
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_consignee_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "consignee",
        {
            "code": "CONSIGNEE-D1",
            "name": "consignee name",
            "country": "consignee country",
            "city": "consignee city",
            "email": "consignee@example.com",
            "phone": "consignee phone",
            "importer_code": "consignee importer_code",
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_notify_party_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "notify_party",
        {
            "name": "notify_party name",
            "shipment_ref": "notify_party shipment_ref",
            "country": "notify_party country",
            "email": "notify_party@example.com",
            "phone": "notify_party phone",
        },
        invalid="active",
        valid="closed",
        duplicate=True,
    )


def test_overseas_agent_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "overseas_agent",
        {
            "code": "OVERSEAS_AGENT-D1",
            "name": "overseas_agent name",
            "country": "overseas_agent country",
            "city": "overseas_agent city",
            "email": "overseas_agent@example.com",
            "commission_bp": 248,
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_customs_broker_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "customs_broker",
        {
            "code": "CUSTOMS_BROKER-D1",
            "name": "customs_broker name",
            "licence_no": "customs_broker licence_no",
            "country": "customs_broker country",
            "email": "customs_broker@example.com",
            "fee_cents": 168500,
        },
        invalid="closed",
        valid="suspended",
        duplicate=True,
    )


def test_client_account_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "client_account",
        {
            "code": "CLIENT_ACCOUNT-D1",
            "currency": "client_account currency",
            "credit_limit_cents": 182200,
            "balance_cents": 182200,
            "opened_on": "2027-04-06",
        },
        invalid="closed",
        valid="on_hold",
        duplicate=True,
    )


def test_credit_review_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "credit_review",
        {
            "requested_limit_cents": 195900,
            "approved_limit_cents": 195900,
            "reviewed_on": "2027-04-07",
            "reviewer": "credit_review reviewer",
        },
        invalid="rejected",
        valid="approved",
    )


def test_party_address_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "party_address",
        {
            "party_name": "party_address party_name",
            "line_one": "party_address line_one",
            "city": "party_address city",
            "country": "party_address country",
            "postcode": "party_address postcode",
            "is_primary": True,
        },
        invalid="active",
        valid="closed",
    )
