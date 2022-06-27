"""Catalogue declarations: air_cargo."""

from manifestline.declarations import declare

AIR_WAYBILL = declare(
    "air_cargo",
    "air_waybill",
    "issued,in_transit,arrived,delivered,cancelled",
    "number:text:r shipper:ref:shipper consignee:ref:consignee "
    "origin_airport:text:r destination_airport:text:r pieces:count:r "
    "chargeable_grams:grams freight_cents:cents issued_on:date",
    transitions=(
        ("issued", "in_transit"),
        ("issued", "cancelled"),
        ("in_transit", "arrived"),
        ("arrived", "delivered"),
    ),
)
FLIGHT_BOOKING = declare(
    "air_cargo",
    "flight_booking",
    "requested,confirmed,flown,cancelled",
    "reference:text:r air_waybill:ref:air_waybill carrier:ref:carrier "
    "flight_number:text:r departs_on:date:r allocated_grams:grams "
    "allotment_pieces:count rate_cents:cents",
    transitions=(
        ("requested", "confirmed"),
        ("requested", "cancelled"),
        ("confirmed", "flown"),
        ("confirmed", "cancelled"),
    ),
)
ULD = declare(
    "air_cargo",
    "uld",
    "available,built_up,loaded,returned,unserviceable",
    "code:text:r uld_type:enum:ake|pmc|pag|alp:r station:text "
    "tare_grams:grams max_gross_grams:grams lease_cents:cents",
    transitions=(
        ("available", "built_up"),
        ("available", "unserviceable"),
        ("built_up", "loaded"),
        ("loaded", "returned"),
        ("returned", "available"),
        ("unserviceable", "available"),
    ),
)
AIR_SCREENING = declare(
    "air_cargo",
    "air_screening",
    "pending,screened,cleared,held",
    "air_waybill:ref:air_waybill:r reference:text:r "
    "method:enum:xray|eds|etd|physical|known_shipper:r screener:text "
    "screened_on:date pieces_screened:count fee_cents:cents",
    transitions=(
        ("pending", "screened"),
        ("screened", "cleared"),
        ("screened", "held"),
        ("held", "screened"),
    ),
)
KNOWN_SHIPPER = declare(
    "air_cargo",
    "known_shipper",
    "applied,validated,suspended,expired",
    "code:text:r shipper:ref:shipper legal_name:text:r validated_on:date "
    "expires_on:date sites_count:count audit_fee_cents:cents",
    transitions=(
        ("applied", "validated"),
        ("validated", "suspended"),
        ("validated", "expired"),
        ("suspended", "validated"),
    ),
)
AIR_CAPACITY = declare(
    "air_cargo",
    "air_capacity",
    "open,part_sold,sold_out,closed",
    "reference:text:r carrier:ref:carrier origin_airport:text:r "
    "destination_airport:text:r flight_on:date:r capacity_grams:grams:r "
    "booked_grams:grams price_cents:cents",
    transitions=(
        ("open", "part_sold"),
        ("open", "sold_out"),
        ("part_sold", "sold_out"),
        ("part_sold", "closed"),
        ("sold_out", "closed"),
    ),
)
DIM_WEIGHT_CHECK = declare(
    "air_cargo",
    "dim_weight_check",
    "measured,accepted,disputed,adjusted",
    "air_waybill:ref:air_waybill:r reference:text:r length_mm:mm:r "
    "width_mm:mm:r height_mm:mm:r volumetric_grams:grams actual_grams:grams "
    "adjustment_cents:cents",
    transitions=(
        ("measured", "accepted"),
        ("measured", "disputed"),
        ("disputed", "adjusted"),
        ("adjusted", "accepted"),
    ),
)
AIRLINE_CLAIM = declare(
    "air_cargo",
    "airline_claim",
    "filed,under_review,settled,rejected",
    "air_waybill:ref:air_waybill:r reference:text:r "
    "claim_type:enum:loss|damage|delay|shortage:r claimed_cents:cents:r "
    "settled_cents:cents pieces_affected:count filed_on:date",
    transitions=(
        ("filed", "under_review"),
        ("under_review", "settled"),
        ("under_review", "rejected"),
    ),
)

ENTITIES = (
    AIR_WAYBILL,
    FLIGHT_BOOKING,
    ULD,
    AIR_SCREENING,
    KNOWN_SHIPPER,
    AIR_CAPACITY,
    DIM_WEIGHT_CHECK,
    AIRLINE_CLAIM,
)
