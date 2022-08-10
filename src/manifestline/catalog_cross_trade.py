"""Catalogue declarations: cross_trade."""

from manifestline.declarations import declare

CROSS_TRADE_BOOKING = declare(
    "cross_trade",
    "cross_trade_booking",
    "requested,confirmed,in_transit,delivered,cancelled",
    "reference:text:r shipper:ref:shipper consignee:ref:consignee "
    "origin_country:text:r destination_country:text:r commodity:text:r "
    "freight_cents:cents load_on:date",
    transitions=(
        "requested>confirmed requested>cancelled confirmed>in_transit "
        "confirmed>cancelled in_transit>delivered"
    ),
)
SWITCH_BILL_REQUEST = declare(
    "cross_trade",
    "switch_bill_request",
    "requested,approved,rejected,issued",
    "cross_trade_booking:ref:cross_trade_booking:r reference:text:r "
    "original_shipper:text:r new_shipper:text:r "
    "reason:enum:resale|triangular_trade|confidentiality|correction "
    "fee_cents:cents requested_on:date",
    transitions="requested>approved requested>rejected approved>issued",
)
TRIANGULAR_TRADE_LEG = declare(
    "cross_trade",
    "triangular_trade_leg",
    "planned,invoiced,paid,closed",
    "cross_trade_booking:ref:cross_trade_booking:r code:text:r "
    "leg_role:enum:origin_sale|intermediate_sale|final_sale:r "
    "seller:text:r buyer:text:r invoice_value_cents:cents margin_bp:bp",
    transitions="planned>invoiced planned>closed invoiced>paid paid>closed",
)
CROSS_TRADE_DOCUMENT_PACK = declare(
    "cross_trade",
    "cross_trade_document_pack",
    "preparing,checked,dispatched,received",
    "cross_trade_booking:ref:cross_trade_booking:r code:text:r "
    "document_type:enum:commercial_invoice|packing_list|certificate_origin|bill_of_lading:r "
    "copies:count issued_on:date courier_cents:cents",
    transitions="preparing>checked checked>dispatched dispatched>received",
)
CONFIDENTIALITY_INSTRUCTION = declare(
    "cross_trade",
    "confidentiality_instruction",
    "requested,approved,applied,revoked",
    "cross_trade_booking:ref:cross_trade_booking:r reference:text:r "
    "masked_fields:text:r "
    "instruction_type:enum:hide_shipper|hide_consignee|hide_origin|hide_value:r "
    "approved_by:text handling_cents:cents",
    transitions=("requested>approved requested>revoked approved>applied applied>revoked"),
)
CROSS_TRADE_SETTLEMENT = declare(
    "cross_trade",
    "cross_trade_settlement",
    "pending,part_paid,settled,overdue,written_off",
    "cross_trade_booking:ref:cross_trade_booking:r invoice:ref:invoice "
    "reference:text:r settlement_currency:text:r amount_cents:cents:r "
    "exchange_bp:bp due_on:date",
    transitions=(
        "pending>part_paid pending>settled pending>overdue part_paid>settled "
        "overdue>settled overdue>written_off"
    ),
)
THIRD_COUNTRY_INSPECTION = declare(
    "cross_trade",
    "third_country_inspection",
    "scheduled,passed,failed,rectified",
    "cross_trade_booking:ref:cross_trade_booking:r code:text:r "
    "inspection_port:text:r inspector:text:r defect_count:count "
    "fee_cents:cents inspected_on:date",
    transitions="scheduled>passed scheduled>failed failed>rectified rectified>passed",
)
CROSS_TRADE_AGENT_APPOINTMENT = declare(
    "cross_trade",
    "cross_trade_agent_appointment",
    "nominated,contracted,active,terminated",
    "cross_trade_booking:ref:cross_trade_booking:r code:text:r "
    "agent_name:text:r country:text:r commission_bp:bp retainer_cents:cents "
    "appointed_on:date",
    transitions="nominated>contracted nominated>terminated contracted>active active>terminated",
)

ENTITIES = (
    CROSS_TRADE_BOOKING,
    SWITCH_BILL_REQUEST,
    TRIANGULAR_TRADE_LEG,
    CROSS_TRADE_DOCUMENT_PACK,
    CONFIDENTIALITY_INSTRUCTION,
    CROSS_TRADE_SETTLEMENT,
    THIRD_COUNTRY_INSPECTION,
    CROSS_TRADE_AGENT_APPOINTMENT,
)
