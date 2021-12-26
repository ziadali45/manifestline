"""Catalogue declarations: operations."""

from manifestline.declarations import declare

JOB_FILE = declare(
    "operations",
    "job_file",
    "open,in_progress,closed,archived",
    "reference:text:r shipment:ref:shipment owner:text opened_on:date",
)
JOB_NOTE = declare(
    "operations",
    "job_note",
    "open,closed",
    "job_file:ref:job_file:r author:text:r body:text:r noted_on:date",
)
HANDOVER = declare(
    "operations",
    "handover",
    "draft,sent,accepted,rejected",
    "job_file:ref:job_file:r from_user:text:r to_user:text:r due_on:date",
)
ESCALATION = declare(
    "operations",
    "escalation",
    "open,acknowledged,resolved,closed",
    "subject:text:r severity:enum:low|medium|high|critical:r owner:text opened_on:date",
)
SLA_BREACH = declare(
    "operations",
    "sla_breach",
    "recorded,explained,credited,closed",
    "shipment:ref:shipment:r sla_name:text:r breached_on:date credit_cents:cents",
)
SERVICE_INCIDENT = declare(
    "operations",
    "service_incident",
    "open,investigating,resolved,closed",
    "title:text:r severity:enum:low|medium|high|critical:r opened_on:date owner:text",
)
CORRECTIVE_ACTION = declare(
    "operations",
    "corrective_action",
    "open,in_progress,done,verified",
    "service_incident:ref:service_incident:r action:text:r owner:text due_on:date",
)
OPERATIONS_REVIEW = declare(
    "operations",
    "operations_review",
    "scheduled,held,actions_open,closed",
    "period_label:text:r held_on:date chair:text decisions:text",
)

ENTITIES = (
    JOB_FILE,
    JOB_NOTE,
    HANDOVER,
    ESCALATION,
    SLA_BREACH,
    SERVICE_INCIDENT,
    CORRECTIVE_ACTION,
    OPERATIONS_REVIEW,
)
