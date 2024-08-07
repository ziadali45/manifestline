"""Catalogue declarations: lng_terminal_operations."""

from manifestline.declarations import declare

LNG_CARGO = declare(
    "lng_cargo",
    "nominated,berthed,discharging,stored,regasified,cancelled",
    "reference:text:r trade_kind:enum:spot|term|tolling:r "
    "operation:enum:import|export|reload|transshipment:r parcel_grams:grams "
    "freight_cents:cents arrival_on:date",
    transitions="nominated>berthed nominated>cancelled berthed>discharging discharging>stored "
    "stored>regasified",
)
LNG_STORAGE_TANK = declare(
    "lng_storage_tank",
    "available,filling,holding,emptying,maintenance",
    "lng_cargo:ref:lng_cargo:r code:text:r "
    "tank_kind:enum:full_containment|membrane|single_containment:r capacity_grams:grams "
    "heel_bp:bp storage_cents:cents gauged_on:date",
    transitions="available>filling filling>holding holding>emptying emptying>available "
    "holding>maintenance maintenance>available",
)
LNG_REGASIFICATION_RUN = declare(
    "lng_regasification_run",
    "scheduled,vaporising,sendout,completed,aborted",
    "lng_cargo:ref:lng_cargo:r code:text:r "
    "vaporiser_kind:enum:open_rack|submerged_combustion|ambient_air:r sendout_grams:grams "
    "vaporiser_count:count regasification_cents:cents run_on:date",
    transitions="scheduled>vaporising vaporising>sendout sendout>completed vaporising>aborted",
)
LNG_LOADING_ARM_INSPECTION = declare(
    "lng_loading_arm_inspection",
    "scheduled,inspected,passed,failed,rectified",
    "lng_cargo:ref:lng_cargo:r code:text:r arm_kind:enum:liquid|vapour|hybrid:r "
    "seal_count:count defect_count:count inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>rectified "
    "rectified>passed",
)
LNG_BOILOFF_GAS_RECORD = declare(
    "lng_boiloff_gas_record",
    "monitoring,captured,reliquefied,closed",
    "lng_cargo:ref:lng_cargo:r code:text:r "
    "disposition:enum:fuel_gas|reliquefied|flared|vented:r boiloff_grams:grams "
    "recovery_bp:bp handling_cents:cents recorded_on:date",
    transitions="monitoring>captured captured>reliquefied reliquefied>closed",
)
LNG_TRUCK_LOADING = declare(
    "lng_truck_loading",
    "booked,loading,loaded,dispatched,cancelled",
    "lng_cargo:ref:lng_cargo:r code:text:r haulier_name:text:r loaded_grams:grams "
    "truck_count:count loading_cents:cents loaded_on:date",
    transitions="booked>loading booked>cancelled loading>loaded loaded>dispatched",
)
LNG_GAS_QUALITY_TEST = declare(
    "lng_gas_quality_test",
    "sampled,analysed,certified,rejected",
    "lng_cargo:ref:lng_cargo:r code:text:r sample_kind:enum:cargo|tank|sendout:r "
    "methane_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>analysed analysed>certified analysed>rejected",
)
LNG_BERTH_COMPATIBILITY = declare(
    "lng_berth_compatibility",
    "requested,assessed,approved,rejected",
    "lng_cargo:ref:lng_cargo:r code:text:r vessel_name:text:r manifold_mm:mm "
    "mooring_count:count assessment_cents:cents assessed_on:date",
    transitions="requested>assessed assessed>approved assessed>rejected",
)
ENTITIES = (
    LNG_CARGO,
    LNG_STORAGE_TANK,
    LNG_REGASIFICATION_RUN,
    LNG_LOADING_ARM_INSPECTION,
    LNG_BOILOFF_GAS_RECORD,
    LNG_TRUCK_LOADING,
    LNG_GAS_QUALITY_TEST,
    LNG_BERTH_COMPATIBILITY,
)
