"""Catalogue declarations: rail_rolling_stock_logistics."""

from manifestline.declarations import declare

ROLLING_STOCK_CONSIGNMENT = declare(
    "rolling_stock_consignment",
    "ordered,formed,shipped,delivered,cancelled",
    "reference:text:r "
    "vehicle_kind:enum:locomotive|passenger_coach|freight_wagon|tram|multiple_unit:r "
    "move_kind:enum:own_wheels|flat_wagon|ship_deck|road_trailer:r "
    "vehicle_count:count freight_cents:cents ship_on:date",
    transitions="ordered>formed ordered>cancelled formed>shipped shipped>delivered",
)
ROLLING_STOCK_WORKS_LOT = declare(
    "rolling_stock_works_lot",
    "received,inspected,accepted,rejected",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "works_name:text:r vehicle_count:count vehicle_grams:grams vehicle_cents:cents "
    "received_on:date",
    transitions="received>inspected received>rejected inspected>accepted accepted>rejected",
)
ROLLING_STOCK_WHEEL_PROFILE_RUN = declare(
    "rolling_stock_wheel_profile_run",
    "queued,turning,measured,completed,failed",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "profile_kind:enum:freight|passenger|tram|locomotive:r wheelset_count:count "
    "turned_grams:grams turning_cents:cents turned_on:date",
    transitions="queued>turning turning>measured measured>completed turning>failed failed>queued",
)
ROLLING_STOCK_BRAKE_TEST = declare(
    "rolling_stock_brake_test",
    "sampled,pressurised,passed,failed,retested",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "brake_force_bp:bp leakage_bp:bp sample_count:count testing_cents:cents "
    "tested_on:date",
    transitions="sampled>pressurised pressurised>passed pressurised>failed "
    "failed>retested retested>passed retested>failed",
)
ROLLING_STOCK_GAUGE_CLEARANCE = declare(
    "rolling_stock_gauge_clearance",
    "drafted,surveyed,cleared,rejected",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "gauge_kind:enum:standard|broad|metre|dual:r route_count:count "
    "clearance_cents:cents surveyed_on:date",
    transitions="drafted>surveyed surveyed>cleared surveyed>rejected",
)
ROLLING_STOCK_DEPOT_RECEIPT = declare(
    "rolling_stock_depot_receipt",
    "expected,received,stored,released,damaged",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "depot_name:text:r vehicle_count:count stored_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
ROLLING_STOCK_COUPLING_ORDER = declare(
    "rolling_stock_coupling_order",
    "requested,coupled,brake_checked,despatched,cancelled",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "vehicle_count:count coupled_grams:grams coupling_cents:cents ordered_on:date",
    transitions="requested>coupled requested>cancelled "
    "coupled>brake_checked brake_checked>despatched",
)
ROLLING_STOCK_PAINT_SHOP_ORDER = declare(
    "rolling_stock_paint_shop_order",
    "booked,primed,painted,released,failed",
    "rolling_stock_consignment:ref:rolling_stock_consignment:r code:text:r "
    "livery_kind:enum:operator|lease_white|heritage|test:r panel_count:count "
    "paint_grams:grams painting_cents:cents painted_on:date",
    transitions="booked>primed primed>painted painted>released painted>failed failed>booked",
)
