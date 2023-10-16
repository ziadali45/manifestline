"""Catalogue declarations: ballast_water."""

from manifestline.declarations import declare

BALLAST_WATER_PLAN = declare(
    "ballast_water_plan",
    "drafted,approved,in_force,superseded,cancelled",
    "reference:text:r booking:ref:booking container:ref:container "
    "vessel_name:text:r "
    "method:enum:d1_exchange|d2_treatment|retention|reception_facility:r "
    "tank_count:count capacity_cbm:count plan_cents:cents approved_on:date",
    transitions="drafted>approved drafted>cancelled approved>in_force "
    "approved>cancelled in_force>superseded",
)
BALLAST_TREATMENT_RUN = declare(
    "ballast_treatment_run",
    "started,treating,completed,failed",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r "
    "system_type:enum:uv|electrochlorination|ozone|chemical:r volume_cbm:count "
    "energy_kwh:count treatment_cents:cents run_on:date",
    transitions="started>treating treating>completed treating>failed",
)
BALLAST_SAMPLING_RECORD = declare(
    "ballast_sampling_record",
    "requested,sampled,analysed,compliant,non_compliant",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r tank_name:text:r "
    "organisms_per_cbm:count sample_fee_cents:cents sampled_on:date",
    transitions="requested>sampled sampled>analysed analysed>compliant analysed>non_compliant",
)
BALLAST_DISCHARGE_LOG = declare(
    "ballast_discharge_log",
    "planned,discharging,completed,halted",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r port_name:text:r "
    "volume_cbm:count discharge_cents:cents discharged_on:date",
    transitions="planned>discharging discharging>completed discharging>halted halted>discharging",
)
BALLAST_EXEMPTION_REQUEST = declare(
    "ballast_exemption_request",
    "submitted,under_review,granted,refused",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r route_name:text:r "
    "risk_score_bp:bp application_cents:cents submitted_on:date",
    transitions="submitted>under_review under_review>granted under_review>refused",
)
BALLAST_TANK_INSPECTION = declare(
    "ballast_tank_inspection",
    "scheduled,inspected,sound,defective,repaired",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r tank_name:text:r "
    "coating_condition:enum:good|fair|poor:r defect_count:count "
    "inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>sound inspected>defective "
    "defective>repaired repaired>sound",
)
BALLAST_RECORD_BOOK_ENTRY = declare(
    "ballast_record_book_entry",
    "entered,signed,verified,corrected",
    "ballast_water_plan:ref:ballast_water_plan:r code:text:r officer_name:text:r "
    "entry_count:count admin_cents:cents entered_on:date",
    transitions="entered>signed signed>verified verified>corrected corrected>verified",
)
BALLAST_UPTAKE_RECORD = declare(
    "ballast_uptake_record",
    "planned,uptaking,completed,aborted",
    "ballast_water_plan:ref:ballast_water_plan:r container:ref:container "
    "code:text:r port_name:text:r volume_cbm:count uptake_cents:cents "
    "uptake_on:date",
    transitions="planned>uptaking planned>aborted uptaking>completed uptaking>aborted",
)

ENTITIES = (
    BALLAST_WATER_PLAN,
    BALLAST_TREATMENT_RUN,
    BALLAST_SAMPLING_RECORD,
    BALLAST_DISCHARGE_LOG,
    BALLAST_EXEMPTION_REQUEST,
    BALLAST_TANK_INSPECTION,
    BALLAST_RECORD_BOOK_ENTRY,
    BALLAST_UPTAKE_RECORD,
)
