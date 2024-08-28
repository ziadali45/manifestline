"""Catalogue declarations: flexitank_liquid_logistics."""

from manifestline.declarations import declare

FLEXITANK_SHIPMENT = declare(
    "flexitank_shipment",
    "booked,fitted,loaded,in_transit,discharged,cancelled",
    "reference:text:r "
    "liquid_kind:enum:base_oil|latex|wine|juice_concentrate|glycerine|industrial_chemical:r "
    "tank_count:count freight_cents:cents load_on:date",
    transitions="booked>fitted booked>cancelled fitted>loaded loaded>in_transit "
    "in_transit>discharged",
)
FLEXITANK_INSTALLATION = declare(
    "flexitank_installation",
    "inspected,fitted,pressure_tested,approved,rejected",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r container_count:count "
    "bulkhead_fitted:bool installation_cents:cents fitted_on:date",
    transitions="inspected>fitted inspected>rejected fitted>pressure_tested "
    "pressure_tested>approved pressure_tested>rejected",
)
FLEXITANK_LOADING_RECORD = declare(
    "flexitank_loading_record",
    "connected,loading,loaded,sealed,rejected",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r loaded_grams:grams "
    "fill_share_bp:bp loading_cents:cents loaded_on:date",
    transitions="connected>loading connected>rejected loading>loaded loaded>sealed "
    "loading>rejected",
)
FLEXITANK_CONTAINER_SUITABILITY_CHECK = declare(
    "flexitank_container_suitability_check",
    "scheduled,checked,passed,failed,repaired",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r checked_count:count "
    "defect_count:count check_cents:cents checked_on:date",
    transitions="scheduled>checked checked>passed checked>failed failed>repaired repaired>checked",
)
FLEXITANK_HEATING_PAD_ORDER = declare(
    "flexitank_heating_pad_order",
    "requested,fitted,heating,completed,cancelled",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r pad_count:count "
    "target_temp_c:count heating_cents:cents ordered_on:date",
    transitions="requested>fitted requested>cancelled fitted>heating heating>completed",
)
FLEXITANK_DISCHARGE_RECORD = declare(
    "flexitank_discharge_record",
    "connected,discharging,discharged,heel_measured,rejected",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r discharged_grams:grams "
    "heel_grams:grams discharge_cents:cents discharged_on:date",
    transitions="connected>discharging connected>rejected discharging>discharged "
    "discharged>heel_measured",
)
FLEXITANK_DISPOSAL_CERTIFICATE = declare(
    "flexitank_disposal_certificate",
    "collected,recycled,certified,rejected",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r "
    "disposal_kind:enum:recycled|energy_recovery|landfill:r tank_count:count "
    "disposal_cents:cents collected_on:date",
    transitions="collected>recycled recycled>certified recycled>rejected",
)
FLEXITANK_LEAK_INCIDENT = declare(
    "flexitank_leak_incident",
    "reported,contained,assessed,closed,escalated",
    "flexitank_shipment:ref:flexitank_shipment:r code:text:r leaked_grams:grams "
    "cleanup_cents:cents reported_on:date",
    transitions="reported>contained contained>assessed assessed>closed assessed>escalated "
    "escalated>closed",
)
ENTITIES = (
    FLEXITANK_SHIPMENT,
    FLEXITANK_INSTALLATION,
    FLEXITANK_LOADING_RECORD,
    FLEXITANK_CONTAINER_SUITABILITY_CHECK,
    FLEXITANK_HEATING_PAD_ORDER,
    FLEXITANK_DISCHARGE_RECORD,
    FLEXITANK_DISPOSAL_CERTIFICATE,
    FLEXITANK_LEAK_INCIDENT,
)
