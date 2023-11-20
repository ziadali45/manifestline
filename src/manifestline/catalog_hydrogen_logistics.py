"""Catalogue declarations: hydrogen_logistics."""

from manifestline.declarations import declare

HYDROGEN_CONSIGNMENT = declare(
    "hydrogen_consignment",
    "booked,filled,certified,in_transit,delivered,cancelled",
    "reference:text:r "
    "carrier_form:enum:compressed_gas|liquid|ammonia|lohc|metal_hydride:r "
    "end_use:enum:refuelling|industrial|power|marine|rail:r vessel_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>filled booked>cancelled filled>certified certified>in_transit "
    "in_transit>delivered",
)
HYDROGEN_TUBE_TRAILER_INSPECTION = declare(
    "hydrogen_tube_trailer_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r tube_count:count "
    "wall_thickness_mm:mm defect_count:count inspection_cents:cents "
    "inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
HYDROGEN_LIQUEFACTION_BATCH = declare(
    "hydrogen_liquefaction_batch",
    "queued,liquefied,stored,loaded,dispatched",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r feed_grams:grams "
    "boiloff_bp:bp tank_count:count liquefaction_cents:cents liquefied_on:date",
    transitions="queued>liquefied liquefied>stored stored>loaded loaded>dispatched",
)
HYDROGEN_REFUELLING_DELIVERY = declare(
    "hydrogen_refuelling_delivery",
    "planned,routed,delivered,metered,invoiced",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r "
    "station_name:text:r dispensed_grams:grams hose_count:count "
    "delivery_cents:cents delivered_on:date",
    transitions="planned>routed routed>delivered delivered>metered metered>invoiced",
)
HYDROGEN_LEAK_TEST = declare(
    "hydrogen_leak_test",
    "prepared,pressurised,tested,passed,failed",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r "
    "method:enum:helium_sniffer|pressure_decay|bubble|sensor_array:r "
    "joint_count:count leak_rate_bp:bp test_cents:cents tested_on:date",
    transitions="prepared>pressurised pressurised>tested tested>passed tested>failed",
)
HYDROGEN_BOILOFF_RECORD = declare(
    "hydrogen_boiloff_record",
    "monitoring,vented,recovered,closed",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r vented_grams:grams "
    "recovery_bp:bp vent_count:count handling_cents:cents recorded_on:date",
    transitions="monitoring>vented vented>recovered recovered>closed",
)
HYDROGEN_CYLINDER_BUNDLE = declare(
    "hydrogen_cylinder_bundle",
    "assembled,filled,valved,shipped,returned",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r "
    "valve_kind:enum:cga350|cga580|din477:r cylinder_count:count "
    "bundle_weight_grams:grams bundle_cents:cents filled_on:date",
    transitions="assembled>filled filled>valved valved>shipped shipped>returned",
)
HYDROGEN_PURITY_CERTIFICATE = declare(
    "hydrogen_purity_certificate",
    "sampled,analysed,certified,rejected",
    "hydrogen_consignment:ref:hydrogen_consignment:r code:text:r "
    "grade:enum:fuel_cell|industrial|research:r sample_count:count impurity_bp:bp "
    "certificate_cents:cents sampled_on:date",
    transitions="sampled>analysed analysed>certified analysed>rejected",
)
ENTITIES = (
    HYDROGEN_CONSIGNMENT,
    HYDROGEN_TUBE_TRAILER_INSPECTION,
    HYDROGEN_LIQUEFACTION_BATCH,
    HYDROGEN_REFUELLING_DELIVERY,
    HYDROGEN_LEAK_TEST,
    HYDROGEN_BOILOFF_RECORD,
    HYDROGEN_CYLINDER_BUNDLE,
    HYDROGEN_PURITY_CERTIFICATE,
)
