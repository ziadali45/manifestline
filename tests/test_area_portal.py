"""Outcome tests for the portal catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_portal_user_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "portal_user",
        {"email": "portal_user@example.com", "display_name": "portal_user display_name"},
        invalid="suspended",
        valid="active",
        duplicate=True,
    )


def test_portal_access_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "portal_access",
        {"scope": "shipments", "granted_on": "2027-04-02"},
        invalid="expired",
        valid="revoked",
    )


def test_shared_document_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shared_document",
        {"shared_on": "2027-04-03", "expires_on": "2027-04-03"},
        invalid="revoked",
        valid="viewed",
    )


def test_message_thread_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "message_thread",
        {"subject": "message_thread subject", "opened_on": "2027-04-04"},
        invalid="closed",
        valid="answered",
    )


def test_notification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "notification",
        {"subject": "notification subject", "sent_on": "2027-04-05"},
        invalid="failed",
        valid="sent",
    )


def test_subscription_preference_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "subscription_preference",
        {"event_kind": "subscription_preference event_kind", "channel": "email"},
        invalid="active",
        valid="paused",
    )


def test_api_key_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_key_record",
        {
            "label": "api_key_record label",
            "key_prefix": "api_key_record key_prefix",
            "created_on": "2027-04-07",
        },
        invalid="expired",
        valid="revoked",
    )


def test_webhook_endpoint_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "webhook_endpoint",
        {
            "url": "webhook_endpoint url",
            "event_kind": "webhook_endpoint event_kind",
            "secret_ref": "webhook_endpoint secret_ref",
        },
        invalid="closed",
        valid="paused",
    )
