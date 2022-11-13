"""Catalogue declarations: mining_logistics."""

from manifestline.declarations import declare

MINING_FREIGHT_PROGRAMME = declare(
    "mining_logistics",
    "mining_freight_programme",
    "drafted,active,suspended,completed,terminated",
    "code:text:r shipper:ref:shipper mine_name:text:r "
    "commodity:enum:gold|copper|iron_ore|bauxite|coal|lithium:r "
    "annual_tonnes:count contract_cents:cents starts_on:date ends_on:date",
    transitions="drafted>active drafted>terminated active>suspended active>completed "
    "suspended>active",
)
ORE_EXPORT_SHIPMENT = declare(
    "mining_logistics",
    "ore_export_shipment",
    "planned,stockpiled,loaded,sailed,discharged,rejected",
    "mining_freight_programme:ref:mining_freight_programme:r reference:text:r "
    "load_port:text:r discharge_port:text tonnes:count:r moisture_bp:bp "
    "freight_cents:cents load_on:date",
    transitions="planned>stockpiled planned>rejected stockpiled>loaded loaded>sailed "
    "sailed>discharged",
)
CONCENTRATE_LOT = declare(
    "mining_logistics",
    "concentrate_lot",
    "sampled,assayed,blended,shipped,rejected",
    "mining_freight_programme:ref:mining_freight_programme:r code:text:r "
    "grade_bp:bp:r moisture_bp:bp weight_grams:grams value_cents:cents "
    "sampled_on:date",
    transitions="sampled>assayed assayed>blended assayed>rejected blended>shipped",
)
MINING_EQUIPMENT_DELIVERY = declare(
    "mining_logistics",
    "mining_equipment_delivery",
    "planned,packed,shipped,delivered,commissioned,delayed",
    "mining_freight_programme:ref:mining_freight_programme:r code:text:r "
    "equipment_name:text:r unit_count:count:r weight_grams:grams "
    "freight_cents:cents eta_on:date",
    transitions="planned>packed packed>shipped packed>delayed shipped>delivered "
    "delayed>shipped delivered>commissioned",
)
REAGENT_SUPPLY_DELIVERY = declare(
    "mining_logistics",
    "reagent_supply_delivery",
    "planned,approved,shipped,delivered,quarantined",
    "mining_freight_programme:ref:mining_freight_programme:r code:text:r "
    "reagent_name:text:r drum_count:count:r hazmat_class:text "
    "freight_cents:cents deliver_on:date",
    transitions="planned>approved approved>shipped shipped>delivered shipped>quarantined "
    "quarantined>delivered",
)
MINE_FUEL_DELIVERY = declare(
    "mining_logistics",
    "mine_fuel_delivery",
    "scheduled,loaded,delivered,reconciled,cancelled",
    "mining_freight_programme:ref:mining_freight_programme:r reference:text:r "
    "fuel_type:enum:diesel|petrol|lpg:r litres:count:r tanker_count:count "
    "cost_cents:cents deliver_on:date",
    transitions="scheduled>loaded scheduled>cancelled loaded>delivered delivered>reconciled",
)
ASSAY_SAMPLE_CONSIGNMENT = declare(
    "mining_logistics",
    "assay_sample_consignment",
    "collected,dispatched,received,reported,lost",
    "mining_freight_programme:ref:mining_freight_programme:r code:text:r "
    "sample_count:count:r lab_name:text:r weight_grams:grams "
    "courier_cents:cents dispatched_on:date",
    transitions="collected>dispatched dispatched>received dispatched>lost received>reported",
)
CAMP_SUPPLY_DELIVERY = declare(
    "mining_logistics",
    "camp_supply_delivery",
    "planned,packed,dispatched,delivered,short",
    "mining_freight_programme:ref:mining_freight_programme:r code:text:r "
    "ration_days:count:r headcount:count pallet_count:count "
    "freight_cents:cents deliver_on:date",
    transitions="planned>packed packed>dispatched dispatched>delivered dispatched>short "
    "short>delivered",
)

ENTITIES = (
    MINING_FREIGHT_PROGRAMME,
    ORE_EXPORT_SHIPMENT,
    CONCENTRATE_LOT,
    MINING_EQUIPMENT_DELIVERY,
    REAGENT_SUPPLY_DELIVERY,
    MINE_FUEL_DELIVERY,
    ASSAY_SAMPLE_CONSIGNMENT,
    CAMP_SUPPLY_DELIVERY,
)
