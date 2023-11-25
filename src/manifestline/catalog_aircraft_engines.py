"""Catalogue declarations: aircraft_engines."""

from manifestline.declarations import declare

AERO_ENGINE_CONSIGNMENT = declare(
    "aero_engine_consignment",
    "booked,prepared,crated,in_transit,delivered,cancelled",
    "reference:text:r engine_family:enum:turbofan|turboprop|turboshaft|apu:r "
    "thrust_class:enum:regional|narrowbody|widebody|business:r module_count:count "
    "dry_weight_grams:grams freight_cents:cents ships_on:date",
    transitions="booked>prepared booked>cancelled prepared>crated prepared>cancelled "
    "crated>in_transit in_transit>delivered",
)
AERO_ENGINE_STAND_ALLOCATION = declare(
    "aero_engine_stand_allocation",
    "requested,allocated,inspected,in_use,returned",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "stand_type:enum:transport_stand|shop_stand|bootstrap_kit:r stand_weight_grams:grams "
    "caster_count:count stand_cents:cents allocated_on:date",
    transitions="requested>allocated allocated>inspected inspected>in_use in_use>returned",
)
AERO_ENGINE_BORESCOPE_REPORT = declare(
    "aero_engine_borescope_report",
    "scheduled,scoped,reviewed,accepted,escalated",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "inspection_stage:enum:pre_dispatch|post_arrival|lease_return:r blade_defect_count:count "
    "ports_inspected:count borescope_cents:cents scoped_on:date",
    transitions="scheduled>scoped scoped>reviewed reviewed>accepted reviewed>escalated",
)
AERO_ENGINE_PRESERVATION_RECORD = declare(
    "aero_engine_preservation_record",
    "planned,inhibited,sealed,monitored,expired",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "method:enum:oil_inhibition|desiccant|nitrogen_purge|vapour_corrosion:r humidity_bp:bp "
    "desiccant_bags:count preservation_cents:cents preserved_on:date",
    transitions="planned>inhibited inhibited>sealed sealed>monitored monitored>expired",
)
AERO_ENGINE_EXPORT_CLEARANCE = declare(
    "aero_engine_export_clearance",
    "applied,screened,licensed,refused,expired",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "control_regime:enum:dual_use|military_list|sanctions_screen|end_use:r "
    "licence_valid_days:count screening_hits:count clearance_cents:cents licensed_on:date",
    transitions="applied>screened screened>licensed screened>refused licensed>expired",
)
AERO_ENGINE_SHOCK_MONITOR = declare(
    "aero_engine_shock_monitor",
    "fitted,armed,in_transit,downloaded,flagged",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "device_type:enum:shock_tilt|temperature|humidity|gps_tracker:r tilt_threshold_bp:bp "
    "battery_bp:bp monitor_cents:cents fitted_on:date",
    transitions="fitted>armed armed>in_transit in_transit>downloaded in_transit>flagged "
    "flagged>downloaded",
)
AERO_ENGINE_TEST_CELL_SLOT = declare(
    "aero_engine_test_cell_slot",
    "requested,booked,tested,passed,failed",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "test_type:enum:acceptance|performance|vibration|leak_check:r run_minutes:count "
    "fuel_burn_grams:grams test_cents:cents tested_on:date",
    transitions="requested>booked booked>tested tested>passed tested>failed",
)
AERO_ENGINE_RELEASE_NOTE = declare(
    "aero_engine_release_note",
    "drafted,signed,issued,superseded",
    "aero_engine_consignment:ref:aero_engine_consignment:r code:text:r "
    "release_form:enum:easa_form_1|faa_8130|dual_release:r certifying_staff:text:r "
    "page_count:count release_cents:cents issued_on:date",
    transitions="drafted>signed signed>issued issued>superseded",
)

ENTITIES = (
    AERO_ENGINE_CONSIGNMENT,
    AERO_ENGINE_STAND_ALLOCATION,
    AERO_ENGINE_BORESCOPE_REPORT,
    AERO_ENGINE_PRESERVATION_RECORD,
    AERO_ENGINE_EXPORT_CLEARANCE,
    AERO_ENGINE_SHOCK_MONITOR,
    AERO_ENGINE_TEST_CELL_SLOT,
    AERO_ENGINE_RELEASE_NOTE,
)
