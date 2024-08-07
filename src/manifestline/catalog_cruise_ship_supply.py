"""Catalogue declarations: cruise_ship_supply."""

from manifestline.declarations import declare

CRUISE_SUPPLY_ORDER = declare(
    "cruise_supply_order",
    "ordered,confirmed,loaded,closed,cancelled",
    "reference:text:r "
    "supply_category:enum:provisions|beverage|technical|hotel|medical|fuel_additives:r "
    "service_window:enum:turnaround|overnight|dry_dock|at_anchor:r pallet_count:count "
    "freight_cents:cents deliver_on:date",
    transitions="ordered>confirmed ordered>cancelled confirmed>loaded loaded>closed",
)
CRUISE_SUPPLY_PROVISION_LOT = declare(
    "cruise_supply_provision_lot",
    "picked,chilled,loaded,accepted,rejected",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r "
    "storage_zone:enum:dry|chilled|frozen|bonded:r case_count:count lot_weight_grams:grams "
    "lot_cents:cents picked_on:date",
    transitions="picked>chilled picked>rejected chilled>loaded loaded>accepted loaded>rejected",
)
CRUISE_SUPPLY_COLD_CHAIN_CHECK = declare(
    "cruise_supply_cold_chain_check",
    "scheduled,checked,passed,failed,rectified",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r sensor_count:count "
    "excursion_bp:bp check_cents:cents checked_on:date",
    transitions="scheduled>checked checked>passed checked>failed failed>rectified rectified>passed",
)
CRUISE_SUPPLY_BONDED_STORE_ISSUE = declare(
    "cruise_supply_bonded_store_issue",
    "requested,approved,issued,reconciled,refused",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r store_name:text:r "
    "bottle_count:count issue_weight_grams:grams issue_cents:cents issued_on:date",
    transitions="requested>approved requested>refused approved>issued issued>reconciled",
)
CRUISE_SUPPLY_WATER_BUNKERING = declare(
    "cruise_supply_water_bunkering",
    "booked,hose_connected,pumping,completed,aborted",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r berth_name:text:r "
    "hose_count:count delivered_grams:grams bunkering_cents:cents bunkered_on:date",
    transitions="booked>hose_connected booked>aborted hose_connected>pumping pumping>completed "
    "pumping>aborted",
)
CRUISE_SUPPLY_WASTE_OFFLOAD = declare(
    "cruise_supply_waste_offload",
    "declared,inspected,offloaded,certified,rejected",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r "
    "waste_kind:enum:food|glass|plastic|oily|sewage|medical:r skip_count:count "
    "waste_grams:grams offload_cents:cents offloaded_on:date",
    transitions="declared>inspected declared>rejected inspected>offloaded offloaded>certified",
)
CRUISE_SUPPLY_CREW_TRANSFER = declare(
    "cruise_supply_crew_transfer",
    "booked,documented,transferred,embarked,cancelled",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r "
    "transfer_kind:enum:joining|leaving|medical:r crew_count:count baggage_grams:grams "
    "escort_required:bool transfer_cents:cents transfer_on:date",
    transitions="booked>documented booked>cancelled documented>transferred transferred>embarked",
)
CRUISE_SUPPLY_SPARE_PART_DELIVERY = declare(
    "cruise_supply_spare_part_delivery",
    "picked,packed,delivered,fitted,returned",
    "cruise_supply_order:ref:cruise_supply_order:r code:text:r part_name:text:r "
    "part_count:count part_weight_grams:grams delivery_cents:cents delivered_on:date",
    transitions="picked>packed picked>returned packed>delivered delivered>fitted "
    "delivered>returned",
)
ENTITIES = (
    CRUISE_SUPPLY_ORDER,
    CRUISE_SUPPLY_PROVISION_LOT,
    CRUISE_SUPPLY_COLD_CHAIN_CHECK,
    CRUISE_SUPPLY_BONDED_STORE_ISSUE,
    CRUISE_SUPPLY_WATER_BUNKERING,
    CRUISE_SUPPLY_WASTE_OFFLOAD,
    CRUISE_SUPPLY_CREW_TRANSFER,
    CRUISE_SUPPLY_SPARE_PART_DELIVERY,
)
