"""Catalogue declarations: polar_shipping."""

from manifestline.declarations import declare

POLAR_VOYAGE = declare(
    "polar_voyage",
    "booked,provisioned,departed,ice_transit,arrived,cancelled",
    "reference:text:r vessel_class:enum:pc3|pc5|pc7|icebreaker:r "
    "route_zone:enum:northeast_passage|northwest_passage|transpolar|antarctic:r "
    "container_count:count freight_cents:cents sail_on:date",
    transitions="booked>provisioned booked>cancelled provisioned>departed departed>ice_transit "
    "ice_transit>arrived",
)
POLAR_ICE_ESCORT = declare(
    "polar_ice_escort",
    "requested,assigned,escorting,released,stood_down",
    "polar_voyage:ref:polar_voyage:r code:text:r escort_vessel:text:r ice_thickness_mm:mm "
    "channel_width_mm:mm escort_cents:cents escorted_on:date",
    transitions="requested>assigned assigned>escorting escorting>released assigned>stood_down",
)
POLAR_COLD_WEATHER_KIT = declare(
    "polar_cold_weather_kit",
    "packed,checked,loaded,deployed,returned,failed",
    "polar_voyage:ref:polar_voyage:r code:text:r kit_kind:enum:survival|heating|deicing|medical:r "
    "suit_count:count kit_weight_grams:grams kit_cents:cents packed_on:date",
    transitions="packed>checked checked>loaded loaded>deployed deployed>returned checked>failed",
)
POLAR_ICE_CHART_BRIEFING = declare(
    "polar_ice_chart_briefing",
    "issued,reviewed,acknowledged,superseded",
    "polar_voyage:ref:polar_voyage:r code:text:r chart_count:count concentration_bp:bp "
    "briefing_cents:cents issued_on:date",
    transitions="issued>reviewed reviewed>acknowledged reviewed>superseded",
)
POLAR_FUEL_CACHE = declare(
    "polar_fuel_cache",
    "staged,inspected,loaded,delivered,verified,rejected",
    "polar_voyage:ref:polar_voyage:r code:text:r fuel_grams:grams drum_count:count "
    "cache_cents:cents staged_on:date",
    transitions="staged>inspected inspected>loaded loaded>delivered delivered>verified "
    "inspected>rejected",
)
POLAR_CREW_MEDICAL_SCREEN = declare(
    "polar_crew_medical_screen",
    "scheduled,screened,cleared,failed,reviewed",
    "polar_voyage:ref:polar_voyage:r code:text:r clinic_name:text:r crew_count:count "
    "screening_cents:cents screened_on:date",
    transitions="scheduled>screened screened>cleared screened>failed failed>reviewed "
    "reviewed>cleared",
)
POLAR_RESUPPLY_DROP = declare(
    "polar_resupply_drop",
    "planned,loaded,flown,dropped,confirmed,aborted",
    "polar_voyage:ref:polar_voyage:r code:text:r drop_weight_grams:grams pallet_count:count "
    "drop_cents:cents dropped_on:date",
    transitions="planned>loaded loaded>flown flown>dropped dropped>confirmed flown>aborted",
)
POLAR_HULL_ICE_INSPECTION = declare(
    "polar_hull_ice_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "polar_voyage:ref:polar_voyage:r code:text:r plate_count:count coating_thickness_mm:mm "
    "inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
ENTITIES = (
    POLAR_VOYAGE,
    POLAR_ICE_ESCORT,
    POLAR_COLD_WEATHER_KIT,
    POLAR_ICE_CHART_BRIEFING,
    POLAR_FUEL_CACHE,
    POLAR_CREW_MEDICAL_SCREEN,
    POLAR_RESUPPLY_DROP,
    POLAR_HULL_ICE_INSPECTION,
)
