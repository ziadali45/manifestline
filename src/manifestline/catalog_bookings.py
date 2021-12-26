"""Catalogue declarations: bookings."""

from manifestline.declarations import declare

BOOKING = declare(
    "bookings",
    "booking",
    "draft,confirmed,cancelled,completed",
    "reference:text:r shipper:ref:shipper:r consignee:ref:consignee "
    "mode:enum:sea|air|road|rail:r origin:text:r destination:text:r ready_on:date "
    "pieces:count gross_grams:grams",
    transitions=(
        ("draft", "confirmed"),
        ("draft", "cancelled"),
        ("confirmed", "completed"),
        ("confirmed", "cancelled"),
    ),
)
BOOKING_LEG = declare(
    "bookings",
    "booking_leg",
    "planned,booked,departed,arrived,cancelled",
    "booking:ref:booking:r carrier:ref:carrier origin:text:r destination:text:r "
    "departs_on:date arrives_on:date",
)
SPACE_REQUEST = declare(
    "bookings",
    "space_request",
    "requested,granted,waitlisted,rejected",
    "booking:ref:booking:r carrier:ref:carrier:r containers:count "
    "requested_on:date response_on:date",
)
RATE_QUOTE = declare(
    "bookings",
    "rate_quote",
    "draft,sent,accepted,expired,rejected",
    "reference:text:r shipper:ref:shipper:r origin:text:r destination:text:r "
    "mode:enum:sea|air|road|rail:r total_cents:cents valid_until:date "
    "margin_bp:bp",
    transitions=(
        ("draft", "sent"),
        ("sent", "accepted"),
        ("sent", "expired"),
        ("sent", "rejected"),
    ),
)
QUOTE_LINE = declare(
    "bookings",
    "quote_line",
    "open,closed",
    "rate_quote:ref:rate_quote:r description:text:r amount_cents:cents:r quantity:count",
)
BOOKING_AMENDMENT = declare(
    "bookings",
    "booking_amendment",
    "requested,approved,rejected,applied",
    "booking:ref:booking:r field_name:text:r old_value:text new_value:text:r reason:text",
)
EQUIPMENT_REQUEST = declare(
    "bookings",
    "equipment_request",
    "requested,allocated,rejected,returned",
    "booking:ref:booking:r equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r "
    "quantity:count:r needed_on:date",
)
CUT_OFF = declare(
    "bookings",
    "cut_off",
    "open,passed,waived",
    "booking:ref:booking:r kind:enum:documentation|gate_in|vgm|customs:r due_on:date:r met_on:date",
)

ENTITIES = (
    BOOKING,
    BOOKING_LEG,
    SPACE_REQUEST,
    RATE_QUOTE,
    QUOTE_LINE,
    BOOKING_AMENDMENT,
    EQUIPMENT_REQUEST,
    CUT_OFF,
)
