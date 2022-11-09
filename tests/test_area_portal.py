"""Outcome tests for the portal catalogue area."""


def test_portal_user_behaviour(behaviour) -> None:
    behaviour(
        "portal_user",
        "suspended>active",
        email="portal_user@example.com",
        display_name="portal_user display_name",
    )


def test_portal_access_behaviour(behaviour) -> None:
    behaviour("portal_access", "expired>revoked", scope="shipments", granted_on="2027-04-02")


def test_shared_document_behaviour(behaviour) -> None:
    behaviour("shared_document", "revoked>viewed", shared_on="2027-04-03", expires_on="2027-04-03")


def test_message_thread_behaviour(behaviour) -> None:
    behaviour(
        "message_thread",
        "closed>answered",
        subject="message_thread subject",
        opened_on="2027-04-04",
    )


def test_notification_behaviour(behaviour) -> None:
    behaviour("notification", "failed>sent", subject="notification subject", sent_on="2027-04-05")


def test_subscription_preference_behaviour(behaviour) -> None:
    behaviour(
        "subscription_preference",
        "active>paused",
        event_kind="subscription_preference event_kind",
        channel="email",
    )


def test_api_key_record_behaviour(behaviour) -> None:
    behaviour(
        "api_key_record",
        "expired>revoked",
        label="api_key_record label",
        key_prefix="api_key_record key_prefix",
        created_on="2027-04-07",
    )


def test_webhook_endpoint_behaviour(behaviour) -> None:
    behaviour(
        "webhook_endpoint",
        "closed>paused",
        url="webhook_endpoint url",
        event_kind="webhook_endpoint event_kind",
        secret_ref="webhook_endpoint secret_ref",
    )
