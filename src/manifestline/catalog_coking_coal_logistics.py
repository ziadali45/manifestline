"""Catalogue declarations: coking_coal_logistics."""

from manifestline.declarations import declare

COKING_COAL_SHIPMENT = declare(
    "coking_coal_shipment",
    "nominated,stockpiled,loaded,delivered,cancelled",
    "reference:text:r "
    "coal_kind:enum:hard_coking|semi_hard|semi_soft|pulverised_injection|thermal_blend:r "
    "rank_class:enum:prime|premium|standard|secondary:r wagon_count:count freight_cents:cents "
    "ship_on:date",
    transitions="nominated>stockpiled nominated>cancelled stockpiled>loaded loaded>delivered",
)
COKING_COAL_WASH_LOT = declare(
    "coking_coal_wash_lot",
    "received,washed,dried,stockpiled,rejected",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r plant_name:text:r "
    "wagon_count:count lot_weight_grams:grams washing_cents:cents washed_on:date",
    transitions="received>washed received>rejected washed>dried dried>stockpiled washed>rejected",
)
COKING_COAL_QUALITY_CERTIFICATE = declare(
    "coking_coal_quality_certificate",
    "sampled,tested,passed,failed,retested",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r ash_bp:bp sulphur_bp:bp "
    "volatile_matter_bp:bp sample_count:count test_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
COKING_COAL_BLEND_RECIPE = declare(
    "coking_coal_blend_recipe",
    "drafted,approved,blending,completed,superseded",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r "
    "blend_kind:enum:binary|ternary|quaternary:r target_csr_bp:bp component_count:count "
    "blending_cents:cents approved_on:date",
    transitions="drafted>approved drafted>superseded approved>blending approved>superseded "
    "blending>completed",
)
COKING_COAL_STOCKPILE_RECEIPT = declare(
    "coking_coal_stockpile_receipt",
    "expected,received,stored,reclaimed,heated",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r stockyard_name:text:r "
    "wagon_count:count stored_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>reclaimed received>heated heated>stored",
)
COKING_COAL_DANGEROUS_GOODS_DECLARATION = declare(
    "coking_coal_dangerous_goods_declaration",
    "drafted,declared,verified,rejected",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r "
    "hazard_kind:enum:self_heating|methane_emitting|non_hazardous:r gas_bp:bp hold_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
COKING_COAL_RAIL_CONSIST = declare(
    "coking_coal_rail_consist",
    "assembled,loading,loaded,departed,held",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r rail_operator:text:r "
    "wagon_count:count consist_grams:grams haulage_cents:cents assembled_on:date",
    transitions="assembled>loading assembled>held loading>loaded loaded>departed held>assembled",
)
COKING_COAL_PORT_LOADING_ORDER = declare(
    "coking_coal_port_loading_order",
    "requested,loading,trimmed,completed,cancelled",
    "coking_coal_shipment:ref:coking_coal_shipment:r code:text:r loader_name:text:r "
    "hold_count:count loaded_grams:grams loading_cents:cents ordered_on:date",
    transitions="requested>loading requested>cancelled loading>trimmed trimmed>completed",
)
