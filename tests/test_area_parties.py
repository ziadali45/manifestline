"""Outcome tests for the parties catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_shipper_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "shipper")


def test_shipper_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "shipper")


def test_consignee_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "consignee")


def test_consignee_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "consignee")


def test_notify_party_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "notify_party")


def test_notify_party_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "notify_party")


def test_overseas_agent_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "overseas_agent")


def test_overseas_agent_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "overseas_agent")


def test_customs_broker_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "customs_broker")


def test_customs_broker_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "customs_broker")


def test_client_account_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "client_account")


def test_client_account_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "client_account")


def test_credit_review_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "credit_review")


def test_credit_review_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "credit_review")


def test_party_address_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "party_address")


def test_party_address_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "party_address")
