"""Catalogue declarations: beverage_logistics."""

from manifestline.declarations import declare

BEVERAGE_CONSIGNMENT = declare(
    "beverage_consignment",
    "booked,picked,chilled,in_transit,delivered,cancelled",
    "reference:text:r beverage_kind:enum:beer|wine|spirits|soft_drink|juice:r "
    "channel:enum:retail|on_trade|ecommerce|export:r case_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>picked booked>cancelled picked>chilled chilled>in_transit "
    "in_transit>delivered",
)
BEVERAGE_TEMPERATURE_LOG = declare(
    "beverage_temperature_log",
    "monitoring,alerted,corrected,closed",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "logger_kind:enum:probe|strip|telemetry:r reading_count:count excursion_bp:bp "
    "logging_cents:cents recorded_on:date",
    transitions="monitoring>alerted monitoring>closed alerted>corrected corrected>closed",
)
BEVERAGE_KEG_POOL = declare(
    "beverage_keg_pool",
    "collected,washed,filled,dispatched,returned",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "keg_kind:enum:steel|pet|one_way:r keg_count:count keg_diameter_mm:mm "
    "deposit_cents:cents washed_on:date",
    transitions="collected>washed washed>filled filled>dispatched dispatched>returned",
)
BEVERAGE_BOTTLE_INSPECTION = declare(
    "beverage_bottle_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "beverage_consignment:ref:beverage_consignment:r code:text:r line_name:text:r "
    "bottle_count:count chipped_count:count inspection_cents:cents "
    "inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
BEVERAGE_ROUTE_DELIVERY = declare(
    "beverage_route_delivery",
    "planned,routed,delivered,signed,invoiced",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "outlet_name:text:r crate_count:count empties_count:count "
    "delivery_cents:cents delivered_on:date",
    transitions="planned>routed routed>delivered delivered>signed signed>invoiced",
)
BEVERAGE_EXCISE_STAMP_BATCH = declare(
    "beverage_excise_stamp_batch",
    "requested,printed,applied,verified,voided",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "stamp_kind:enum:neck|body|cap:r stamp_count:count duty_cents:cents "
    "applied_on:date",
    transitions="requested>printed printed>applied applied>verified printed>voided",
)
BEVERAGE_COLD_CHAIN_AUDIT = declare(
    "beverage_cold_chain_audit",
    "scheduled,audited,compliant,noncompliant,closed",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "auditor_name:text:r checkpoint_count:count compliance_bp:bp "
    "audit_cents:cents audited_on:date",
    transitions="scheduled>audited audited>compliant audited>noncompliant compliant>closed "
    "noncompliant>closed",
)
BEVERAGE_BREAKAGE_CLAIM = declare(
    "beverage_breakage_claim",
    "reported,assessed,approved,rejected,paid",
    "beverage_consignment:ref:beverage_consignment:r code:text:r "
    "cause:enum:handling|frost|collision:r broken_count:count claim_cents:cents "
    "reported_on:date",
    transitions="reported>assessed assessed>approved assessed>rejected approved>paid",
)
ENTITIES = (
    BEVERAGE_CONSIGNMENT,
    BEVERAGE_TEMPERATURE_LOG,
    BEVERAGE_KEG_POOL,
    BEVERAGE_BOTTLE_INSPECTION,
    BEVERAGE_ROUTE_DELIVERY,
    BEVERAGE_EXCISE_STAMP_BATCH,
    BEVERAGE_COLD_CHAIN_AUDIT,
    BEVERAGE_BREAKAGE_CLAIM,
)
