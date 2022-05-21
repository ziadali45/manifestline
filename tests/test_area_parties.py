"""Outcome tests for the parties catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_shipper_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shipper",
        {
            "code": "SHIPPER-D1",
            "name": "name value",
            "country": "country value",
            "city": "city value",
            "email": "shipper@example.com",
            "credit_limit_cents": 123400,
            "payment_terms_days": 7,
            "tax_id": "tax_id value",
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
            "name": "name value",
            "country": "country value",
            "city": "city value",
            "email": "consignee@example.com",
            "phone": "phone value",
            "importer_code": "importer_code value",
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
            "name": "name value",
            "shipment_ref": "shipment_ref value",
            "country": "country value",
            "email": "notify_party@example.com",
            "phone": "phone value",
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
            "name": "name value",
            "country": "country value",
            "city": "city value",
            "email": "overseas_agent@example.com",
            "commission_bp": 250,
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
            "name": "name value",
            "licence_no": "licence_no value",
            "country": "country value",
            "email": "customs_broker@example.com",
            "fee_cents": 123400,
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
            "currency": "currency value",
            "credit_limit_cents": 123400,
            "balance_cents": 123400,
            "opened_on": "2027-04-01",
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
            "requested_limit_cents": 123400,
            "approved_limit_cents": 123400,
            "reviewed_on": "2027-04-01",
            "reviewer": "reviewer value",
        },
        invalid="rejected",
        valid="approved",
    )


def test_party_address_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "party_address",
        {
            "party_name": "party_name value",
            "line_one": "line_one value",
            "city": "city value",
            "country": "country value",
            "postcode": "postcode value",
            "is_primary": True,
        },
        invalid="active",
        valid="closed",
    )
