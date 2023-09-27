"""Catalogue declarations: offshore_supply."""

from manifestline.declarations import declare

OFFSHORE_SUPPLY_RUN = declare(
    "offshore_supply_run",
    "planned,loading,sailing,alongside,discharged,cancelled",
    "reference:text:r platform_name:text:r supply_vessel:text:r "
    "deck_cargo_grams:grams charter_cents:cents sailing_on:date "
    "booking:ref:booking",
    transitions="planned>loading planned>cancelled loading>sailing "
    "sailing>alongside alongside>discharged",
)
PLATFORM_CARGO_ITEM = declare(
    "platform_cargo_item",
    "manifested,loaded,delivered,returned",
    "offshore_supply_run:ref:offshore_supply_run:r code:text:r "
    "description:text:r weight_grams:grams lift_count:count "
    "manifested_on:date value_cents:cents",
    transitions="manifested>loaded loaded>delivered loaded>returned",
)
OFFSHORE_CREW_TRANSFER = declare(
    "offshore_crew_transfer",
    "booked,briefed,transferred,completed,cancelled",
    "offshore_supply_run:ref:offshore_supply_run:r reference:text:r "
    "passenger_count:count:r "
    "transfer_kind:enum:helicopter|survival_capsule|gangway:r "
    "transfer_on:date fare_cents:cents",
    transitions="booked>briefed booked>cancelled briefed>transferred transferred>completed",
)
DECK_CONTAINER_STOW = declare(
    "deck_container_stow",
    "planned,lashed,inspected,released",
    "offshore_supply_run:ref:offshore_supply_run:r "
    "container:ref:container code:text:r bay:text:r lashing_count:count "
    "stowed_on:date handling_cents:cents",
    transitions="planned>lashed lashed>inspected inspected>released",
)
RIG_FUEL_DELIVERY = declare(
    "rig_fuel_delivery",
    "ordered,pumped,metered,invoiced",
    "offshore_supply_run:ref:offshore_supply_run:r reference:text:r "
    "fuel_kind:enum:marine_gas_oil|methanol|base_oil:r "
    "litres_count:count:r delivered_on:date amount_cents:cents",
    transitions="ordered>pumped pumped>metered metered>invoiced",
)
OFFSHORE_WASTE_BACKLOAD = declare(
    "offshore_waste_backload",
    "declared,contained,landed,disposed",
    "offshore_supply_run:ref:offshore_supply_run:r code:text:r "
    "waste_kind:enum:oily_water|drill_cuttings|scrap|sewage:r "
    "weight_grams:grams declared_on:date disposal_cents:cents",
    transitions="declared>contained contained>landed landed>disposed",
)
PLATFORM_STANDBY_CHARGE = declare(
    "platform_standby_charge",
    "accrued,approved,disputed,invoiced",
    "offshore_supply_run:ref:offshore_supply_run:r reference:text:r "
    "standby_hours:count:r weather_kind:enum:swell|fog|wind|lightning:r "
    "accrued_on:date amount_cents:cents",
    transitions="accrued>approved accrued>disputed approved>invoiced disputed>approved",
)
SUPPLY_VESSEL_INSPECTION = declare(
    "supply_vessel_inspection",
    "scheduled,passed,failed,rectified",
    "offshore_supply_run:ref:offshore_supply_run:r code:text:r "
    "inspector:text:r inspected_on:date:r defect_count:count "
    "fee_cents:cents",
    transitions="scheduled>passed scheduled>failed failed>rectified rectified>passed",
)

ENTITIES = (
    OFFSHORE_SUPPLY_RUN,
    PLATFORM_CARGO_ITEM,
    OFFSHORE_CREW_TRANSFER,
    DECK_CONTAINER_STOW,
    RIG_FUEL_DELIVERY,
    OFFSHORE_WASTE_BACKLOAD,
    PLATFORM_STANDBY_CHARGE,
    SUPPLY_VESSEL_INSPECTION,
)
