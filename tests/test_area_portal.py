"""Outcome tests for the portal catalogue area."""

import pytest

BEHAVIOUR_CASES = (
    (
        "portal_user",
        "suspended>active",
        {"email": "portal_user@example.com", "display_name": "portal_user display_name"},
    ),
    ("portal_access", "expired>revoked", {"scope": "shipments", "granted_on": "2027-04-02"}),
    ("shared_document", "revoked>viewed", {"shared_on": "2027-04-03", "expires_on": "2027-04-03"}),
    (
        "message_thread",
        "closed>answered",
        {"subject": "message_thread subject", "opened_on": "2027-04-04"},
    ),
    ("notification", "failed>sent", {"subject": "notification subject", "sent_on": "2027-04-05"}),
    (
        "subscription_preference",
        "active>paused",
        {"event_kind": "subscription_preference event_kind", "channel": "email"},
    ),
    (
        "api_key_record",
        "expired>revoked",
        {
            "label": "api_key_record label",
            "key_prefix": "api_key_record key_prefix",
            "created_on": "2027-04-07",
        },
    ),
    (
        "webhook_endpoint",
        "closed>paused",
        {
            "url": "webhook_endpoint url",
            "event_kind": "webhook_endpoint event_kind",
            "secret_ref": "webhook_endpoint secret_ref",
        },
    ),
)


@pytest.mark.parametrize(
    ("entity", "moves", "overrides"),
    BEHAVIOUR_CASES,
    ids=[case[0] for case in BEHAVIOUR_CASES],
)
def test_portal_behaviour(behaviour, entity, moves, overrides) -> None:
    behaviour(entity, moves, **overrides)
