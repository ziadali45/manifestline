"""Catalogue declarations: defence_freight."""

from manifestline.declarations import declare

DEFENCE_CONSIGNMENT = declare(
    "defence_consignment",
    "notified,cleared,loaded,in_transit,delivered,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "cargo_category:enum:vehicles|spares|rations|medical|engineering|communications:r "
    "classification:enum:unclassified|restricted|confidential:r unit_count:count "
    "freight_cents:cents move_on:date",
    transitions="notified>cleared notified>cancelled cleared>loaded cleared>cancelled "
    "loaded>in_transit in_transit>delivered",
)
DEFENCE_MOVEMENT_ORDER = declare(
    "defence_movement_order",
    "drafted,authorised,executing,completed,cancelled",
    "defence_consignment:ref:defence_consignment:r code:text:r route_name:text:r "
    "convoy_vehicles:count movement_cents:cents starts_on:date",
    transitions="drafted>authorised drafted>cancelled authorised>executing executing>completed",
)
DEFENCE_ESCORT_PLAN = declare(
    "defence_escort_plan",
    "proposed,approved,deployed,stood_down",
    "defence_consignment:ref:defence_consignment:r code:text:r "
    "escort_level:enum:police|military|combined:r personnel_count:count "
    "escort_cents:cents deployed_on:date",
    transitions="proposed>approved approved>deployed deployed>stood_down",
)
DEFENCE_SECURITY_CLEARANCE = declare(
    "defence_security_clearance",
    "applied,vetted,granted,refused,revoked",
    "defence_consignment:ref:defence_consignment:r code:text:r holder_name:text:r "
    "clearance_level:enum:baseline|restricted|confidential:r vetting_cents:cents "
    "granted_on:date",
    transitions="applied>vetted vetted>granted vetted>refused granted>revoked",
)
DEFENCE_PACKING_INSPECTION = declare(
    "defence_packing_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "defence_consignment:ref:defence_consignment:r code:text:r "
    "standard:enum:mil_std|commercial|hazmat:r crate_count:count "
    "defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed "
    "failed>rectified rectified>passed",
)
DEFENCE_ROUTE_CLEARANCE = declare(
    "defence_route_clearance",
    "surveyed,assessed,cleared,blocked",
    "defence_consignment:ref:defence_consignment:r code:text:r "
    "bridge_limit_grams:grams route_kilometres:count survey_cents:cents "
    "surveyed_on:date",
    transitions="surveyed>assessed assessed>cleared assessed>blocked blocked>assessed",
)
DEFENCE_CUSTODY_TRANSFER = declare(
    "defence_custody_transfer",
    "prepared,signed,transferred,acknowledged",
    "defence_consignment:ref:defence_consignment:r code:text:r "
    "receiving_unit:text:r seal_count:count transfer_cents:cents "
    "transferred_on:date",
    transitions="prepared>signed signed>transferred transferred>acknowledged",
)
DEFENCE_DELIVERY_RECEIPT = declare(
    "defence_delivery_receipt",
    "expected,received,checked,closed,shortage_reported",
    "defence_consignment:ref:defence_consignment:r container:ref:container "
    "code:text:r received_units:count shortage_units:count receipt_cents:cents "
    "received_on:date",
    transitions="expected>received received>checked checked>closed "
    "checked>shortage_reported shortage_reported>closed",
)

ENTITIES = (
    DEFENCE_CONSIGNMENT,
    DEFENCE_MOVEMENT_ORDER,
    DEFENCE_ESCORT_PLAN,
    DEFENCE_SECURITY_CLEARANCE,
    DEFENCE_PACKING_INSPECTION,
    DEFENCE_ROUTE_CLEARANCE,
    DEFENCE_CUSTODY_TRANSFER,
    DEFENCE_DELIVERY_RECEIPT,
)
