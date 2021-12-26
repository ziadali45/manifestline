"""Catalogue declarations: portal."""

from manifestline.declarations import declare

PORTAL_USER = declare(
    "portal",
    "portal_user",
    "invited,active,suspended,closed",
    "email:text:r client_account:ref:client_account:r display_name:text",
)
PORTAL_ACCESS = declare(
    "portal",
    "portal_access",
    "active,revoked,expired",
    "portal_user:ref:portal_user:r scope:enum:shipments|documents|invoices|all:r granted_on:date",
)
SHARED_DOCUMENT = declare(
    "portal",
    "shared_document",
    "shared,viewed,revoked,expired",
    "document:ref:document:r portal_user:ref:portal_user:r shared_on:date expires_on:date",
)
MESSAGE_THREAD = declare(
    "portal",
    "message_thread",
    "open,answered,closed",
    "subject:text:r client_account:ref:client_account opened_on:date",
)
NOTIFICATION = declare(
    "portal",
    "notification",
    "queued,sent,failed,read",
    "portal_user:ref:portal_user:r subject:text:r sent_on:date",
)
SUBSCRIPTION_PREFERENCE = declare(
    "portal",
    "subscription_preference",
    "active,paused",
    "portal_user:ref:portal_user:r event_kind:text:r channel:enum:email|portal|webhook:r",
)
API_KEY_RECORD = declare(
    "portal",
    "api_key_record",
    "active,revoked,expired",
    "client_account:ref:client_account:r label:text:r key_prefix:text:r created_on:date",
)
WEBHOOK_ENDPOINT = declare(
    "portal",
    "webhook_endpoint",
    "active,paused,closed",
    "client_account:ref:client_account:r url:text:r event_kind:text:r secret_ref:text",
)

ENTITIES = (
    PORTAL_USER,
    PORTAL_ACCESS,
    SHARED_DOCUMENT,
    MESSAGE_THREAD,
    NOTIFICATION,
    SUBSCRIPTION_PREFERENCE,
    API_KEY_RECORD,
    WEBHOOK_ENDPOINT,
)
