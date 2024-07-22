"""Catalogue declarations: shore_power_operations."""

from manifestline.declarations import declare

SHORE_POWER_CONNECTION = declare(
    "shore_power_connection",
    "booked,cable_connected,energised,supplying,disconnected,cancelled",
    "reference:text:r supply_kind:enum:ac_50hz|ac_60hz|dc:r "
    "vessel_kind:enum:container|cruise|ferry|tanker|bulk_carrier:r cable_count:count "
    "freight_cents:cents connect_on:date",
    transitions="booked>cable_connected booked>cancelled cable_connected>energised "
    "energised>supplying supplying>disconnected",
)
SHORE_POWER_METER_READING = declare(
    "shore_power_meter_reading",
    "scheduled,read,validated,invoiced,disputed",
    "shore_power_connection:ref:shore_power_connection:r code:text:r meter_name:text:r "
    "energy_units_count:count load_factor_bp:bp reading_cents:cents read_on:date",
    transitions="scheduled>read read>validated validated>invoiced read>disputed disputed>validated",
)
SHORE_POWER_CABLE_INSPECTION = declare(
    "shore_power_cable_inspection",
    "scheduled,inspected,passed,failed,repaired",
    "shore_power_connection:ref:shore_power_connection:r code:text:r "
    "cable_kind:enum:flexible|fixed|reel_mounted:r insulation_mm:mm defect_count:count "
    "inspection_cents:cents inspected_on:date",
    transitions="scheduled>inspected inspected>passed inspected>failed failed>repaired "
    "repaired>passed",
)
SHORE_POWER_SUBSTATION_MAINTENANCE = declare(
    "shore_power_substation_maintenance",
    "planned,isolated,serviced,tested,returned",
    "shore_power_connection:ref:shore_power_connection:r code:text:r asset_name:text:r "
    "transformer_count:count load_bp:bp maintenance_cents:cents maintained_on:date",
    transitions="planned>isolated isolated>serviced serviced>tested tested>returned "
    "tested>isolated",
)
SHORE_POWER_TARIFF_CONTRACT = declare(
    "shore_power_tariff_contract",
    "drafted,signed,active,expired,terminated",
    "shore_power_connection:ref:shore_power_connection:r code:text:r "
    "tariff_kind:enum:flat|peak|off_peak|demand:r discount_bp:bp berth_count:count "
    "contract_cents:cents signed_on:date",
    transitions="drafted>signed signed>active active>expired active>terminated",
)
SHORE_POWER_FAULT_REPORT = declare(
    "shore_power_fault_report",
    "reported,diagnosed,repaired,closed,escalated",
    "shore_power_connection:ref:shore_power_connection:r code:text:r "
    "fault_kind:enum:trip|overheat|connector_damage|comms_loss:r fault_count:count "
    "repair_cents:cents reported_on:date",
    transitions="reported>diagnosed diagnosed>repaired repaired>closed diagnosed>escalated "
    "escalated>repaired",
)
SHORE_POWER_EMISSIONS_SAVING = declare(
    "shore_power_emissions_saving",
    "calculated,verified,reported,rejected",
    "shore_power_connection:ref:shore_power_connection:r code:text:r "
    "pollutant:enum:co2|nox|sox|particulate:r avoided_grams:grams saving_bp:bp "
    "verification_cents:cents calculated_on:date",
    transitions="calculated>verified verified>reported verified>rejected",
)
SHORE_POWER_BERTH_UPGRADE = declare(
    "shore_power_berth_upgrade",
    "proposed,approved,installed,commissioned,cancelled",
    "shore_power_connection:ref:shore_power_connection:r code:text:r "
    "upgrade_kind:enum:new_connection|capacity_increase|cable_replacement|automation:r "
    "contractor_name:text:r capacity_units_count:count upgrade_cents:cents "
    "completed_on:date",
    transitions="proposed>approved proposed>cancelled approved>installed installed>commissioned",
)
ENTITIES = (
    SHORE_POWER_CONNECTION,
    SHORE_POWER_METER_READING,
    SHORE_POWER_CABLE_INSPECTION,
    SHORE_POWER_SUBSTATION_MAINTENANCE,
    SHORE_POWER_TARIFF_CONTRACT,
    SHORE_POWER_FAULT_REPORT,
    SHORE_POWER_EMISSIONS_SAVING,
    SHORE_POWER_BERTH_UPGRADE,
)
