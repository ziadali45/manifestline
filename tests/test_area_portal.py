"""Outcome tests for the portal catalogue area."""

from conftest import assert_lifecycle, assert_requires_fields
from manifestline.engine import Engine


def test_portal_user_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "portal_user")


def test_portal_user_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "portal_user")


def test_portal_access_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "portal_access")


def test_portal_access_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "portal_access")


def test_shared_document_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "shared_document")


def test_shared_document_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "shared_document")


def test_message_thread_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "message_thread")


def test_message_thread_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "message_thread")


def test_notification_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "notification")


def test_notification_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "notification")


def test_subscription_preference_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "subscription_preference")


def test_subscription_preference_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "subscription_preference")


def test_api_key_record_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "api_key_record")


def test_api_key_record_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "api_key_record")


def test_webhook_endpoint_lifecycle(engine: Engine) -> None:
    assert_lifecycle(engine, "webhook_endpoint")


def test_webhook_endpoint_requires_fields(engine: Engine) -> None:
    assert_requires_fields(engine, "webhook_endpoint")
