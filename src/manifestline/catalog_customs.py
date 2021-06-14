"""Catalogue declarations: customs."""

from manifestline.declarations import declare

CUSTOMS_DECLARATION = declare(
    "customs",
    "customs_declaration",
    "draft,submitted,accepted,released,rejected",
    "reference:text:r shipment:ref:shipment:r broker:ref:customs_broker "
    "regime:enum:import|export|transit|bonded:r submitted_on:date "
    "customs_value_cents:cents",
    transitions=(
        ("draft", "submitted"),
        ("submitted", "accepted"),
        ("submitted", "rejected"),
        ("accepted", "released"),
        ("accepted", "rejected"),
    ),
)
DECLARATION_LINE = declare(
    "customs",
    "declaration_line",
    "open,closed",
    "customs_declaration:ref:customs_declaration:r tariff_code:text:r "
    "description:text:r quantity:count value_cents:cents duty_bp:bp",
)
TARIFF_CODE = declare(
    "customs",
    "tariff_code",
    "active,retired",
    "code:text:r description:text:r duty_bp:bp vat_bp:bp requires_licence:bool",
)
DUTY_ASSESSMENT = declare(
    "customs",
    "duty_assessment",
    "assessed,paid,disputed,settled",
    "customs_declaration:ref:customs_declaration:r duty_cents:cents:r "
    "vat_cents:cents assessed_on:date paid_on:date",
)
CUSTOMS_EXAM = declare(
    "customs",
    "customs_exam",
    "ordered,in_progress,cleared,held",
    "customs_declaration:ref:customs_declaration:r "
    "exam_type:enum:documentary|scan|physical:r ordered_on:date cleared_on:date "
    "cost_cents:cents",
)
PERMIT = declare(
    "customs",
    "permit",
    "applied,granted,expired,refused",
    "reference:text:r shipment:ref:shipment permit_type:text:r issued_on:date expires_on:date",
    transitions=(("applied", "granted"), ("applied", "refused"), ("granted", "expired")),
)
LICENCE = declare(
    "customs",
    "licence",
    "applied,granted,expired,refused",
    "reference:text:r holder:text:r scope:text:r issued_on:date expires_on:date",
)
CLEARANCE_INSTRUCTION = declare(
    "customs",
    "clearance_instruction",
    "draft,sent,acknowledged,completed",
    "shipment:ref:shipment:r broker:ref:customs_broker:r instruction:text:r due_on:date",
)

ENTITIES = (
    CUSTOMS_DECLARATION,
    DECLARATION_LINE,
    TARIFF_CODE,
    DUTY_ASSESSMENT,
    CUSTOMS_EXAM,
    PERMIT,
    LICENCE,
    CLEARANCE_INSTRUCTION,
)
