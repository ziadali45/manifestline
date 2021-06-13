"""Catalogue declarations: carriers."""

from manifestline.declarations import declare

CARRIER = declare(
    "carriers",
    "carrier",
    "active,suspended,closed",
    "code:text:r name:text:r mode:enum:sea|air|road|rail:r country:text contact_email:text",
)
SERVICE_ROUTE = declare(
    "carriers",
    "service_route",
    "active,suspended,closed",
    "code:text:r carrier:ref:carrier:r origin:text:r destination:text:r "
    "transit_days:count frequency_per_week:count",
)
VESSEL_VOYAGE = declare(
    "carriers",
    "vessel_voyage",
    "scheduled,sailing,berthed,completed",
    "vessel_name:text:r voyage_no:text:r carrier:ref:carrier:r origin:text:r "
    "destination:text:r departs_on:date arrives_on:date",
)
FLIGHT_SCHEDULE = declare(
    "carriers",
    "flight_schedule",
    "scheduled,departed,landed,cancelled",
    "flight_no:text:r carrier:ref:carrier:r origin:text:r destination:text:r "
    "departs_on:date capacity_grams:grams",
)
HAULAGE_JOB = declare(
    "carriers",
    "haulage_job",
    "booked,collected,in_transit,delivered,cancelled",
    "reference:text:r shipment:ref:shipment:r carrier:ref:carrier pickup_on:date "
    "delivery_on:date cost_cents:cents",
)
CARRIER_RATE = declare(
    "carriers",
    "carrier_rate",
    "draft,active,expired",
    "carrier:ref:carrier:r origin:text:r destination:text:r amount_cents:cents:r "
    "valid_from:date valid_until:date",
)
CAPACITY_ALLOCATION = declare(
    "carriers",
    "capacity_allocation",
    "requested,confirmed,released,used",
    "carrier:ref:carrier:r service_route:ref:service_route containers:count:r week_start:date",
)
EQUIPMENT_POOL = declare(
    "carriers",
    "equipment_pool",
    "active,closed",
    "carrier:ref:carrier:r depot:text:r "
    "equipment_type:enum:20gp|40gp|40hc|reefer|flat_rack:r available:count",
)

ENTITIES = (
    CARRIER,
    SERVICE_ROUTE,
    VESSEL_VOYAGE,
    FLIGHT_SCHEDULE,
    HAULAGE_JOB,
    CARRIER_RATE,
    CAPACITY_ALLOCATION,
    EQUIPMENT_POOL,
)
