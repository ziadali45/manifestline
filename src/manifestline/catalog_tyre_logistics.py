"""Catalogue declarations: tyre_logistics."""

from manifestline.declarations import declare

TYRE_CONSIGNMENT = declare(
    "tyre_consignment",
    "booked,loaded,in_transit,delivered,cancelled",
    "reference:text:r "
    "tyre_class:enum:passenger|truck|agricultural|earthmover|motorcycle:r "
    "season:enum:summer|winter|all_season:r pallet_count:count freight_cents:cents "
    "ship_on:date",
    transitions="booked>loaded booked>cancelled loaded>in_transit in_transit>delivered",
)
TYRE_BATCH_INSPECTION = declare(
    "tyre_batch_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "tyre_consignment:ref:tyre_consignment:r code:text:r "
    "method:enum:visual|shearography|pressure|bead_scan:r sample_count:count "
    "tread_depth_mm:mm defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
TYRE_RETREAD_RUN = declare(
    "tyre_retread_run",
    "queued,buffed,built,cured,dispatched",
    "tyre_consignment:ref:tyre_consignment:r code:text:r casing_count:count "
    "tread_rubber_grams:grams reject_bp:bp retread_cents:cents cured_on:date",
    transitions="queued>buffed buffed>built built>cured cured>dispatched",
)
TYRE_WAREHOUSE_ALLOCATION = declare(
    "tyre_warehouse_allocation",
    "planned,reserved,picked,shipped,released",
    "tyre_consignment:ref:tyre_consignment:r code:text:r warehouse_name:text:r "
    "bay_count:count pallet_positions:count occupancy_bp:bp allocation_cents:cents "
    "allocated_on:date",
    transitions="planned>reserved reserved>picked picked>shipped planned>released",
)
TYRE_DISPOSAL_CERTIFICATE = declare(
    "tyre_disposal_certificate",
    "drafted,certified,recycled,rejected",
    "tyre_consignment:ref:tyre_consignment:r code:text:r recycler_name:text:r "
    "scrap_grams:grams recovery_bp:bp disposal_cents:cents certified_on:date",
    transitions="drafted>certified certified>recycled drafted>rejected",
)
TYRE_PRESSURE_SENSOR_BATCH = declare(
    "tyre_pressure_sensor_batch",
    "received,paired,tested,shipped,failed",
    "tyre_consignment:ref:tyre_consignment:r code:text:r "
    "valve_kind:enum:rubber|metal|clamp_in:r sensor_count:count battery_bp:bp "
    "sensor_cents:cents tested_on:date",
    transitions="received>paired paired>tested tested>shipped tested>failed",
)
TYRE_FLEET_FITTING = declare(
    "tyre_fleet_fitting",
    "booked,fitted,torqued,invoiced,cancelled",
    "tyre_consignment:ref:tyre_consignment:r code:text:r fleet_name:text:r "
    "wheel_count:count stud_count:count fitting_cents:cents fitted_on:date",
    transitions="booked>fitted booked>cancelled fitted>torqued torqued>invoiced",
)
TYRE_WARRANTY_CLAIM = declare(
    "tyre_warranty_claim",
    "filed,assessed,approved,rejected,paid",
    "tyre_consignment:ref:tyre_consignment:r code:text:r "
    "claim_kind:enum:treadwear|sidewall|bead|workmanship:r claimed_count:count "
    "wear_bp:bp claim_cents:cents filed_on:date",
    transitions="filed>assessed assessed>approved assessed>rejected approved>paid",
)
ENTITIES = (
    TYRE_CONSIGNMENT,
    TYRE_BATCH_INSPECTION,
    TYRE_RETREAD_RUN,
    TYRE_WAREHOUSE_ALLOCATION,
    TYRE_DISPOSAL_CERTIFICATE,
    TYRE_PRESSURE_SENSOR_BATCH,
    TYRE_FLEET_FITTING,
    TYRE_WARRANTY_CLAIM,
)
