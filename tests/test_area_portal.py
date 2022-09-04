"""Outcome tests for the portal catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_portal_user_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "portal_user",
        "suspended",
        "active",
        True,
        email="portal_user@example.com",
        display_name="portal_user display_name",
    )


def test_portal_access_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine, "portal_access", "expired", "revoked", scope="shipments", granted_on="2027-04-02"
    )


def test_shared_document_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shared_document",
        "revoked",
        "viewed",
        shared_on="2027-04-03",
        expires_on="2027-04-03",
    )


def test_message_thread_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "message_thread",
        "closed",
        "answered",
        subject="message_thread subject",
        opened_on="2027-04-04",
    )


def test_notification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "notification",
        "failed",
        "sent",
        subject="notification subject",
        sent_on="2027-04-05",
    )


def test_subscription_preference_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "subscription_preference",
        "active",
        "paused",
        event_kind="subscription_preference event_kind",
        channel="email",
    )


def test_api_key_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_key_record",
        "expired",
        "revoked",
        label="api_key_record label",
        key_prefix="api_key_record key_prefix",
        created_on="2027-04-07",
    )


def test_webhook_endpoint_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "webhook_endpoint",
        "closed",
        "paused",
        url="webhook_endpoint url",
        event_kind="webhook_endpoint event_kind",
        secret_ref="webhook_endpoint secret_ref",
    )
