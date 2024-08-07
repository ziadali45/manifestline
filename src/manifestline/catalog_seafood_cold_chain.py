"""Catalogue declarations: seafood_cold_chain."""

from manifestline.declarations import declare

SEAFOOD_CONSIGNMENT = declare(
    "seafood_consignment",
    "booked,chilled,in_transit,delivered,cancelled",
    "reference:text:r species:enum:salmon|cod|prawn|tuna|mussel:r "
    "product_form:enum:whole|fillet|frozen|live|smoked:r crate_count:count "
    "freight_cents:cents ship_on:date",
    transitions="booked>chilled booked>cancelled chilled>in_transit in_transit>delivered",
)
SEAFOOD_TEMPERATURE_CHECK = declare(
    "seafood_temperature_check",
    "scheduled,probed,passed,failed,rechecked",
    "seafood_consignment:ref:seafood_consignment:r code:text:r "
    "probe_kind:enum:core|surface|logger|infrared:r sample_count:count "
    "excursion_bp:bp check_cents:cents checked_on:date",
    transitions="scheduled>probed probed>passed probed>failed failed>rechecked rechecked>passed",
)
SEAFOOD_ICE_SUPPLY = declare(
    "seafood_ice_supply",
    "ordered,crushed,loaded,reconciled,melted",
    "seafood_consignment:ref:seafood_consignment:r code:text:r "
    "ice_kind:enum:flake|block|slurry|gel_pack:r bag_count:count ice_grams:grams "
    "melt_bp:bp supply_cents:cents loaded_on:date",
    transitions="ordered>crushed crushed>loaded loaded>reconciled loaded>melted",
)
SEAFOOD_GRADING_RUN = declare(
    "seafood_grading_run",
    "queued,sorted,graded,packed,rejected",
    "seafood_consignment:ref:seafood_consignment:r code:text:r "
    "grade:enum:premium|standard|processing:r fish_count:count downgrade_bp:bp "
    "grading_cents:cents graded_on:date",
    transitions="queued>sorted sorted>graded graded>packed sorted>rejected",
)
SEAFOOD_LIVE_TANK = declare(
    "seafood_live_tank",
    "planned,filled,stocked,shipped,emptied",
    "seafood_consignment:ref:seafood_consignment:r code:text:r tank_count:count "
    "water_grams:grams oxygen_bp:bp tank_cents:cents stocked_on:date",
    transitions="planned>filled filled>stocked stocked>shipped shipped>emptied",
)
SEAFOOD_TRACEABILITY_LABEL = declare(
    "seafood_traceability_label",
    "drafted,printed,applied,scanned,voided",
    "seafood_consignment:ref:seafood_consignment:r code:text:r catch_area:text:r "
    "label_count:count scan_count:count label_cents:cents printed_on:date",
    transitions="drafted>printed printed>applied applied>scanned drafted>voided",
)
SEAFOOD_MARKET_DELIVERY = declare(
    "seafood_market_delivery",
    "planned,routed,delivered,weighed,invoiced",
    "seafood_consignment:ref:seafood_consignment:r code:text:r market_name:text:r "
    "delivered_crates:count shortfall_count:count delivery_cents:cents "
    "delivered_on:date",
    transitions="planned>routed routed>delivered delivered>weighed weighed>invoiced",
)
SEAFOOD_HYGIENE_AUDIT = declare(
    "seafood_hygiene_audit",
    "scheduled,audited,passed,failed,closed",
    "seafood_consignment:ref:seafood_consignment:r code:text:r "
    "audit_kind:enum:haccp|hygiene|traceability|allergen:r finding_count:count "
    "score_bp:bp audit_cents:cents audited_on:date",
    transitions="scheduled>audited audited>passed audited>failed passed>closed failed>closed",
)
ENTITIES = (
    SEAFOOD_CONSIGNMENT,
    SEAFOOD_TEMPERATURE_CHECK,
    SEAFOOD_ICE_SUPPLY,
    SEAFOOD_GRADING_RUN,
    SEAFOOD_LIVE_TANK,
    SEAFOOD_TRACEABILITY_LABEL,
    SEAFOOD_MARKET_DELIVERY,
    SEAFOOD_HYGIENE_AUDIT,
)
