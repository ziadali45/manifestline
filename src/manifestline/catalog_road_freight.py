"""Catalogue declarations: road_freight."""

from manifestline.declarations import declare

HAULAGE_ORDER = declare(
    "road_freight",
    "haulage_order",
    "booked,dispatched,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking shipper:ref:shipper "
    "pickup_place:text:r delivery_place:text:r pallets:count "
    "gross_grams:grams haulage_cents:cents collect_on:date",
    transitions=(
        ("booked", "dispatched"),
        ("booked", "cancelled"),
        ("dispatched", "in_transit"),
        ("in_transit", "delivered"),
    ),
)
TRUCK_ASSIGNMENT = declare(
    "road_freight",
    "truck_assignment",
    "assigned,en_route,loaded,completed,cancelled",
    "haulage_order:ref:haulage_order:r registration:text:r driver_name:text "
    "trailer_type:enum:curtain|box|reefer|flatbed|tanker:r "
    "capacity_grams:grams day_rate_cents:cents assigned_on:date",
    transitions=(
        ("assigned", "en_route"),
        ("assigned", "cancelled"),
        ("en_route", "loaded"),
        ("loaded", "completed"),
    ),
)
DRIVER_RECORD = declare(
    "road_freight",
    "driver_record",
    "applied,active,suspended,expired",
    "code:text:r full_name:text:r licence_number:text:r licence_expiry:date "
    "weekly_hours:count wage_cents:cents",
    transitions=(
        ("applied", "active"),
        ("active", "suspended"),
        ("active", "expired"),
        ("suspended", "active"),
    ),
)
CMR_NOTE = declare(
    "road_freight",
    "cmr_note",
    "issued,signed,in_transit,delivered,disputed",
    "haulage_order:ref:haulage_order:r number:text:r consignor:text:r "
    "consignee_name:text:r packages:count gross_grams:grams "
    "declared_value_cents:cents issued_on:date",
    transitions=(
        ("issued", "signed"),
        ("signed", "in_transit"),
        ("in_transit", "delivered"),
        ("delivered", "disputed"),
    ),
)
ROAD_TOLL = declare(
    "road_freight",
    "road_toll",
    "incurred,invoiced,paid,disputed",
    "haulage_order:ref:haulage_order:r reference:text:r toll_road:text:r "
    "country:text:r amount_cents:cents:r distance_km:count tolled_on:date",
    transitions=(
        ("incurred", "invoiced"),
        ("invoiced", "paid"),
        ("invoiced", "disputed"),
        ("disputed", "paid"),
    ),
)
ROAD_DELIVERY_APPOINTMENT = declare(
    "road_freight",
    "road_delivery_appointment",
    "requested,confirmed,arrived,completed,missed",
    "haulage_order:ref:haulage_order:r reference:text:r warehouse:text:r "
    "window_on:date:r bay_number:text waiting_minutes:count "
    "detention_cents:cents",
    transitions=(
        ("requested", "confirmed"),
        ("requested", "missed"),
        ("confirmed", "arrived"),
        ("confirmed", "missed"),
        ("arrived", "completed"),
    ),
)
VEHICLE_INSPECTION = declare(
    "road_freight",
    "vehicle_inspection",
    "scheduled,passed,failed,rectified",
    "code:text:r registration:text:r inspected_on:date:r inspector:text "
    "odometer_km:count defect_count:count fee_cents:cents",
    transitions=(
        ("scheduled", "passed"),
        ("scheduled", "failed"),
        ("failed", "rectified"),
        ("rectified", "passed"),
    ),
)
SUBCONTRACTOR_RATE = declare(
    "road_freight",
    "subcontractor_rate",
    "draft,agreed,active,expired",
    "code:text:r carrier:ref:carrier lane_from:text:r lane_to:text:r "
    "rate_cents:cents:r fuel_surcharge_bp:bp min_pallets:count "
    "valid_until:date",
    transitions=(
        ("draft", "agreed"),
        ("agreed", "active"),
        ("active", "expired"),
    ),
)

ENTITIES = (
    HAULAGE_ORDER,
    TRUCK_ASSIGNMENT,
    DRIVER_RECORD,
    CMR_NOTE,
    ROAD_TOLL,
    ROAD_DELIVERY_APPOINTMENT,
    VEHICLE_INSPECTION,
    SUBCONTRACTOR_RATE,
)
