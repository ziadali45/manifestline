"""Catalogue declarations: digital."""

from manifestline.declarations import declare

EDI_MESSAGE = declare(
    "edi_message",
    "queued,sent,acknowledged,rejected",
    "reference:text:r partner:text:r message_type:enum:iftmin|iftsta|invoic|customs:r sent_on:date",
)
INTEGRATION = declare(
    "integration",
    "draft,active,paused,closed",
    "code:text:r partner:text:r protocol:enum:edi|api|sftp|email:r",
)
DATA_FEED = declare(
    "data_feed",
    "active,paused,closed",
    "code:text:r source:text:r frequency:enum:hourly|daily|weekly:r",
)
MAPPING_RULE = declare(
    "mapping_rule",
    "draft,active,retired",
    "integration:ref:integration:r source_field:text:r target_field:text:r",
)
SYNC_RUN = declare(
    "sync_run",
    "running,completed,failed,partial",
    "integration:ref:integration:r started_on:date records:count errors:count",
    transitions=(("running", "completed"), ("running", "failed"), ("running", "partial")),
)
API_CLIENT = declare(
    "api_client",
    "active,suspended,closed",
    "code:text:r name:text:r contact_email:text",
)
FILE_TRANSFER = declare(
    "file_transfer",
    "queued,sent,received,failed",
    "partner:text:r file_name:text:r direction:enum:inbound|outbound:r transferred_on:date",
)
SYSTEM_INCIDENT = declare(
    "system_incident",
    "open,investigating,resolved,closed",
    "title:text:r severity:enum:low|medium|high|critical:r opened_on:date",
)

ENTITIES = (
    EDI_MESSAGE,
    INTEGRATION,
    DATA_FEED,
    MAPPING_RULE,
    SYNC_RUN,
    API_CLIENT,
    FILE_TRANSFER,
    SYSTEM_INCIDENT,
)
