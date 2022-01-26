"""Catalogue declarations: rail_freight."""

from manifestline.declarations import declare

RAIL_CONSIGNMENT = declare(
    "rail_freight",
    "rail_consignment",
    "booked,in_transit,arrived,delivered,cancelled",
    "reference:text:r shipper:ref:shipper consignee:ref:consignee "
    "origin_station:text:r destination_station:text:r wagons:count "
    "gross_grams:grams freight_cents:cents departs_on:date",
    transitions=(
        ("booked", "in_transit"),
        ("booked", "cancelled"),
        ("in_transit", "arrived"),
        ("arrived", "delivered"),
    ),
)
WAGON_ASSIGNMENT = declare(
    "rail_freight",
    "wagon_assignment",
    "reserved,coupled,dispatched,released,cancelled",
    "rail_consignment:ref:rail_consignment:r number:text:r "
    "wagon_type:enum:covered|open|flat|tank|hopper:r capacity_grams:grams "
    "hire_cents:cents assigned_on:date",
    transitions=(
        ("reserved", "coupled"),
        ("reserved", "cancelled"),
        ("coupled", "dispatched"),
        ("dispatched", "released"),
    ),
)
RAIL_SCHEDULE = declare(
    "rail_freight",
    "rail_schedule",
    "planned,confirmed,departed,arrived,cancelled",
    "reference:text:r carrier:ref:carrier train_number:text:r "
    "origin_station:text:r destination_station:text:r departs_on:date:r "
    "arrives_on:date slots:count",
    transitions=(
        ("planned", "confirmed"),
        ("planned", "cancelled"),
        ("confirmed", "departed"),
        ("departed", "arrived"),
    ),
)
BORDER_TRANSHIPMENT = declare(
    "rail_freight",
    "border_transhipment",
    "arrived_at_border,inspecting,transhipped,held,released",
    "rail_consignment:ref:rail_consignment:r reference:text:r "
    "border_station:text:r gauge_from_mm:mm gauge_to_mm:mm dwell_hours:count "
    "handling_cents:cents arrived_on:date",
    transitions=(
        ("arrived_at_border", "inspecting"),
        ("inspecting", "transhipped"),
        ("inspecting", "held"),
        ("held", "inspecting"),
        ("transhipped", "released"),
    ),
)
RAIL_TARIFF = declare(
    "rail_freight",
    "rail_tariff",
    "draft,published,superseded,withdrawn",
    "code:text:r carrier:ref:carrier origin_station:text:r "
    "destination_station:text:r rate_cents:cents valid_from:date "
    "valid_until:date discount_bp:bp min_grams:grams",
    transitions=(
        ("draft", "published"),
        ("published", "superseded"),
        ("published", "withdrawn"),
    ),
)
TRAIN_SLOT = declare(
    "rail_freight",
    "train_slot",
    "available,reserved,used,expired,cancelled",
    "rail_schedule:ref:rail_schedule:r code:text:r wagon_capacity:count "
    "price_cents:cents slot_on:date",
    transitions=(
        ("available", "reserved"),
        ("available", "expired"),
        ("reserved", "used"),
        ("reserved", "cancelled"),
    ),
)
RAIL_DELAY = declare(
    "rail_freight",
    "rail_delay",
    "reported,investigating,compensated,closed,dismissed",
    "rail_consignment:ref:rail_consignment:r reference:text:r "
    "cause:enum:congestion|locomotive|weather|border|infrastructure:r "
    "delay_minutes:count:r compensation_cents:cents reported_on:date",
    transitions=(
        ("reported", "investigating"),
        ("reported", "dismissed"),
        ("investigating", "compensated"),
        ("investigating", "closed"),
        ("compensated", "closed"),
    ),
)
INTERMODAL_TRANSFER = declare(
    "rail_freight",
    "intermodal_transfer",
    "planned,lifted,transferred,completed,failed",
    "rail_consignment:ref:rail_consignment:r container:ref:container "
    "reference:text:r from_mode:enum:rail|road|sea:r "
    "to_mode:enum:rail|road|sea:r lifts:count handling_cents:cents "
    "transfer_on:date",
    transitions=(
        ("planned", "lifted"),
        ("planned", "failed"),
        ("lifted", "transferred"),
        ("transferred", "completed"),
    ),
)

ENTITIES = (
    RAIL_CONSIGNMENT,
    WAGON_ASSIGNMENT,
    RAIL_SCHEDULE,
    BORDER_TRANSHIPMENT,
    RAIL_TARIFF,
    TRAIN_SLOT,
    RAIL_DELAY,
    INTERMODAL_TRANSFER,
)
