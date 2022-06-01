"""Outcome tests for the portal catalogue area."""

from conftest import assert_behaviour
from manifestline.engine import Engine


def test_portal_user_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "portal_user",
        {"email": "portal_user@example.com", "display_name": "display_name value"},
        invalid="suspended",
        valid="active",
        duplicate=True,
    )


def test_portal_access_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "portal_access",
        {"scope": "shipments", "granted_on": "2027-04-01"},
        invalid="expired",
        valid="revoked",
    )


def test_shared_document_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "shared_document",
        {"shared_on": "2027-04-01", "expires_on": "2027-04-01"},
        invalid="revoked",
        valid="viewed",
    )


def test_message_thread_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "message_thread",
        {"subject": "subject value", "opened_on": "2027-04-01"},
        invalid="closed",
        valid="answered",
    )


def test_notification_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "notification",
        {"subject": "subject value", "sent_on": "2027-04-01"},
        invalid="failed",
        valid="sent",
    )


def test_subscription_preference_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "subscription_preference",
        {"event_kind": "event_kind value", "channel": "email"},
        invalid="active",
        valid="paused",
    )


def test_api_key_record_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "api_key_record",
        {"label": "label value", "key_prefix": "key_prefix value", "created_on": "2027-04-01"},
        invalid="expired",
        valid="revoked",
    )


def test_webhook_endpoint_behaviour(engine: Engine) -> None:
    assert_behaviour(
        engine,
        "webhook_endpoint",
        {"url": "url value", "event_kind": "event_kind value", "secret_ref": "secret_ref value"},
        invalid="closed",
        valid="paused",
    )
