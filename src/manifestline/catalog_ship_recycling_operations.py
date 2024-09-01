"""Catalogue declarations: ship_recycling_operations."""

from manifestline.declarations import declare

SHIP_RECYCLING_PROJECT = declare(
    "ship_recycling_project",
    "contracted,beached,dismantling,completed,cancelled",
    "reference:text:r vessel_kind:enum:bulk_carrier|tanker|container|ferry|offshore:r "
    "yard_name:text:r lightweight_grams:grams freight_cents:cents contracted_on:date",
    transitions="contracted>beached contracted>cancelled beached>dismantling dismantling>completed",
)
SHIP_RECYCLING_INVENTORY = declare(
    "ship_recycling_inventory",
    "surveyed,drafted,passed,failed,approved",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r hazard_count:count "
    "asbestos_grams:grams inventory_cents:cents surveyed_on:date",
    transitions="surveyed>drafted drafted>passed drafted>failed passed>approved",
)
SHIP_RECYCLING_STEEL_LOT = declare(
    "ship_recycling_steel_lot",
    "cut,sorted,weighed,shipped,rejected",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r "
    "steel_form:enum:plate|rerollable|scrap|pipe:r lot_weight_grams:grams lot_cents:cents "
    "cut_on:date",
    transitions="cut>sorted cut>rejected sorted>weighed weighed>shipped weighed>rejected",
)
SHIP_RECYCLING_EQUIPMENT_RESALE = declare(
    "ship_recycling_equipment_resale",
    "removed,tested,listed,sold,scrapped",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r "
    "equipment_kind:enum:main_engine|generator|crane|winch|pump:r unit_count:count "
    "resale_cents:cents removed_on:date",
    transitions="removed>tested tested>listed listed>sold listed>scrapped",
)
SHIP_RECYCLING_WASTE_DISPOSAL = declare(
    "ship_recycling_waste_disposal",
    "collected,manifested,treated,certified,rejected",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r "
    "waste_kind:enum:asbestos|pcb|oily_sludge|paint_chips|bilge_water:r waste_grams:grams "
    "disposal_cents:cents collected_on:date",
    transitions="collected>manifested manifested>treated treated>certified treated>rejected",
)
SHIP_RECYCLING_GAS_FREE_CERTIFICATE = declare(
    "ship_recycling_gas_free_certificate",
    "applied,tested,passed,failed,issued",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r tank_count:count "
    "oxygen_bp:bp certificate_cents:cents tested_on:date",
    transitions="applied>tested tested>passed tested>failed passed>issued",
)
SHIP_RECYCLING_DELIVERY_VOYAGE = declare(
    "ship_recycling_delivery_voyage",
    "planned,sailed,arrived,beached,cancelled",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r "
    "delivery_crew_count:count voyage_days:count delivery_cents:cents sailed_on:date",
    transitions="planned>sailed planned>cancelled sailed>arrived arrived>beached",
)
SHIP_RECYCLING_COMPLETION_STATEMENT = declare(
    "ship_recycling_completion_statement",
    "drafted,reviewed,issued,rejected",
    "ship_recycling_project:ref:ship_recycling_project:r code:text:r recovery_bp:bp "
    "statement_cents:cents issued_on:date",
    transitions="drafted>reviewed reviewed>issued reviewed>rejected",
)
ENTITIES = (
    SHIP_RECYCLING_PROJECT,
    SHIP_RECYCLING_INVENTORY,
    SHIP_RECYCLING_STEEL_LOT,
    SHIP_RECYCLING_EQUIPMENT_RESALE,
    SHIP_RECYCLING_WASTE_DISPOSAL,
    SHIP_RECYCLING_GAS_FREE_CERTIFICATE,
    SHIP_RECYCLING_DELIVERY_VOYAGE,
    SHIP_RECYCLING_COMPLETION_STATEMENT,
)
