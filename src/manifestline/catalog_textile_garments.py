"""Catalogue declarations: textile_garments."""

from manifestline.declarations import declare

GARMENT_SHIPMENT = declare(
    "textile_garments",
    "garment_shipment",
    "planned,packed,in_transit,delivered,held,cancelled",
    "reference:text:r shipment:ref:shipment brand:text:r "
    "garment_type:enum:shirts|dresses|trousers|outerwear|knitwear:r "
    "carton_count:count:r piece_count:count freight_cents:cents "
    "dispatch_on:date delivery_on:date",
    transitions="planned>packed planned>cancelled packed>in_transit in_transit>delivered "
    "in_transit>held held>delivered held>cancelled",
)
FABRIC_LOT = declare(
    "textile_garments",
    "fabric_lot",
    "received,inspected,accepted,rejected,consumed",
    "garment_shipment:ref:garment_shipment:r code:text:r fabric_name:text:r "
    "composition:text roll_count:count:r net_grams:grams cost_cents:cents "
    "received_on:date",
    transitions="received>inspected inspected>accepted inspected>rejected accepted>consumed",
)
GARMENT_INSPECTION = declare(
    "textile_garments",
    "garment_inspection",
    "scheduled,in_progress,passed,failed,closed",
    "garment_shipment:ref:garment_shipment:r code:text:r inspector:text "
    "sample_count:count:r defect_count:count pass_bp:bp fee_cents:cents "
    "inspected_on:date",
    transitions="scheduled>in_progress in_progress>passed in_progress>failed "
    "passed>closed failed>closed",
)
GARMENT_CARTON_PACK = declare(
    "textile_garments",
    "garment_carton_pack",
    "drafted,packing,packed,shipped",
    "garment_shipment:ref:garment_shipment:r code:text:r carton_label:text:r "
    "piece_count:count:r gross_grams:grams length_mm:mm packing_cents:cents "
    "packed_on:date",
    transitions="drafted>packing packing>packed packed>shipped",
)
GARMENT_HANGER_LOAD = declare(
    "textile_garments",
    "garment_hanger_load",
    "planned,loaded,in_transit,unloaded,cancelled",
    "garment_shipment:ref:garment_shipment:r code:text:r "
    "garment_count:count:r rail_count:count freight_cents:cents load_on:date",
    transitions="planned>loaded planned>cancelled loaded>in_transit in_transit>unloaded",
)
TEXTILE_LAB_TEST = declare(
    "textile_garments",
    "textile_lab_test",
    "requested,testing,passed,failed,reported",
    "fabric_lot:ref:fabric_lot:r code:text:r test_name:text:r lab_name:text "
    "result_bp:bp fee_cents:cents tested_on:date",
    transitions="requested>testing testing>passed testing>failed passed>reported failed>reported",
)
GARMENT_REWORK_ORDER = declare(
    "textile_garments",
    "garment_rework_order",
    "raised,approved,reworking,completed,rejected",
    "garment_shipment:ref:garment_shipment:r code:text:r defect_type:text:r "
    "piece_count:count:r rework_cents:cents due_on:date",
    transitions="raised>approved raised>rejected approved>reworking reworking>completed",
)
GARMENT_DISTRIBUTION_PLAN = declare(
    "textile_garments",
    "garment_distribution_plan",
    "drafted,allocated,dispatched,completed,cancelled",
    "garment_shipment:ref:garment_shipment:r code:text:r store_name:text:r "
    "carton_count:count:r allocation_bp:bp distribution_cents:cents "
    "dispatch_on:date",
    transitions="drafted>allocated drafted>cancelled allocated>dispatched dispatched>completed",
)

ENTITIES = (
    GARMENT_SHIPMENT,
    FABRIC_LOT,
    GARMENT_INSPECTION,
    GARMENT_CARTON_PACK,
    GARMENT_HANGER_LOAD,
    TEXTILE_LAB_TEST,
    GARMENT_REWORK_ORDER,
    GARMENT_DISTRIBUTION_PLAN,
)
