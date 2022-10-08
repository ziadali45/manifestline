"""Catalogue declarations: tank_containers."""

from manifestline.declarations import declare

TANK_UNIT = declare(
    "tank_containers",
    "tank_unit",
    "available,leased,in_service,cleaning,maintenance,retired",
    "code:text:r container:ref:container capacity_litres:count:r "
    "lining:enum:stainless|rubber|ptfe|none:r tare_grams:grams "
    "purchase_cents:cents built_on:date",
    transitions="available>leased available>maintenance leased>in_service "
    "in_service>cleaning cleaning>available in_service>maintenance "
    "maintenance>available maintenance>retired",
)
TANK_BOOKING = declare(
    "tank_containers",
    "tank_booking",
    "requested,confirmed,loaded,in_transit,discharged,cancelled",
    "reference:text:r tank_unit:ref:tank_unit:r booking:ref:booking "
    "cargo_name:text:r hazard_class:text freight_cents:cents load_on:date",
    transitions="requested>confirmed requested>cancelled confirmed>loaded "
    "loaded>in_transit in_transit>discharged",
)
TANK_CLEANING_RECORD = declare(
    "tank_containers",
    "tank_cleaning_record",
    "booked,cleaning,inspected,certified,failed",
    "tank_unit:ref:tank_unit:r code:text:r previous_cargo:text:r "
    "wash_type:enum:water|steam|chemical|solvent:r residue_ppm:count "
    "cost_cents:cents cleaned_on:date",
    transitions="booked>cleaning cleaning>inspected inspected>certified inspected>failed "
    "failed>cleaning",
)
TANK_HEATING_RECORD = declare(
    "tank_containers",
    "tank_heating_record",
    "requested,heating,at_temperature,completed",
    "tank_booking:ref:tank_booking:r code:text:r target_celsius:text:r "
    "steam_hours:count heating_cents:cents started_on:date",
    transitions="requested>heating heating>at_temperature at_temperature>completed",
)
TANK_PERIODIC_TEST = declare(
    "tank_containers",
    "tank_periodic_test",
    "scheduled,testing,passed,failed,rectified",
    "tank_unit:ref:tank_unit:r code:text:r "
    "test_type:enum:hydraulic|leak|visual|thickness:r pressure_bar:count "
    "fee_cents:cents tested_on:date next_due_on:date",
    transitions="scheduled>testing testing>passed testing>failed failed>rectified rectified>passed",
)
TANK_REPAIR_ORDER = declare(
    "tank_containers",
    "tank_repair_order",
    "raised,quoted,approved,in_repair,completed,rejected",
    "tank_unit:ref:tank_unit:r reference:text:r defect:text:r "
    "labour_minutes:count repair_cents:cents raised_on:date",
    transitions="raised>quoted quoted>approved quoted>rejected approved>in_repair "
    "in_repair>completed",
)
TANK_LEASE = declare(
    "tank_containers",
    "tank_lease",
    "draft,active,off_hire,closed,cancelled",
    "tank_unit:ref:tank_unit:r reference:text:r lessee_name:text:r "
    "daily_rate_cents:cents deposit_cents:cents start_on:date end_on:date",
    transitions="draft>active draft>cancelled active>off_hire off_hire>closed",
)
CARGO_RESIDUE_DISPOSAL = declare(
    "tank_containers",
    "cargo_residue_disposal",
    "collected,manifested,disposed,certified",
    "tank_cleaning_record:ref:tank_cleaning_record:r code:text:r "
    "waste_type:enum:oily_water|chemical_sludge|solid_residue:r "
    "quantity_grams:grams disposal_cents:cents disposed_on:date",
    transitions="collected>manifested manifested>disposed disposed>certified",
)

ENTITIES = (
    TANK_UNIT,
    TANK_BOOKING,
    TANK_CLEANING_RECORD,
    TANK_HEATING_RECORD,
    TANK_PERIODIC_TEST,
    TANK_REPAIR_ORDER,
    TANK_LEASE,
    CARGO_RESIDUE_DISPOSAL,
)
