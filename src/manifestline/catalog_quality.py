"""Catalogue declarations: quality."""

from manifestline.declarations import declare

QUALITY_AUDIT = declare(
    "quality",
    "quality_audit",
    "scheduled,in_progress,reported,closed",
    "reference:text:r scope:text:r auditor:text scheduled_on:date",
)
NONCONFORMANCE = declare(
    "quality",
    "nonconformance",
    "open,investigating,corrected,closed",
    "reference:text:r description:text:r severity:enum:low|medium|high|critical:r opened_on:date",
)
SUPPLIER_EVALUATION = declare(
    "quality",
    "supplier_evaluation",
    "draft,scored,approved,retired",
    "supplier_name:text:r score_bp:bp evaluated_on:date evaluator:text",
)
PROCESS_DEVIATION = declare(
    "quality",
    "process_deviation",
    "requested,approved,rejected,expired",
    "process_name:text:r reason:text:r expires_on:date",
)
CALIBRATION_RECORD = declare(
    "quality",
    "calibration_record",
    "booked,calibrated,expired",
    "equipment_label:text:r calibrated_on:date expires_on:date",
)
DOCUMENT_CONTROL = declare(
    "quality",
    "document_control",
    "draft,approved,effective,obsolete",
    "code:text:r title:text:r version_label:text:r effective_on:date",
)
TRAINING_NEED = declare(
    "quality",
    "training_need",
    "identified,planned,delivered,verified",
    "team_name:text:r topic:text:r due_on:date",
)
IMPROVEMENT_ACTION = declare(
    "quality",
    "improvement_action",
    "open,in_progress,done,verified",
    "title:text:r owner:text due_on:date saving_cents:cents",
)

ENTITIES = (
    QUALITY_AUDIT,
    NONCONFORMANCE,
    SUPPLIER_EVALUATION,
    PROCESS_DEVIATION,
    CALIBRATION_RECORD,
    DOCUMENT_CONTROL,
    TRAINING_NEED,
    IMPROVEMENT_ACTION,
)
