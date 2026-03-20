"""Catalogue declarations: tin_concentrate_logistics."""

from manifestline.declarations import declare

TIN_CONCENTRATE_CONSIGNMENT = declare(
    "tin_concentrate_consignment",
    "contracted,drummed,shipped,delivered,cancelled",
    "reference:text:r concentrate_kind:enum:cassiterite|stannite_bearing|alluvial|hard_rock:r "
    "destination_kind:enum:smelter|refinery|blending_terminal|trader_warehouse:r drum_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>drummed contracted>cancelled drummed>shipped shipped>delivered",
)
TIN_CONCENTRATE_DRUM_LOT = declare(
    "tin_concentrate_drum_lot",
    "received,sorted,drummed,loaded,rejected",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r mine_name:text:r "
    "drum_count:count concentrate_grams:grams lot_cents:cents received_on:date",
    transitions="received>sorted received>rejected sorted>drummed drummed>loaded",
)
TIN_CONCENTRATE_GRAVITY_BATCH = declare(
    "tin_concentrate_gravity_batch",
    "queued,tabling,concentrated,dried,failed",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r "
    "separation_kind:enum:shaking_table|jig|spiral:r table_count:count recovered_grams:grams "
    "separation_cents:cents run_on:date",
    transitions="queued>tabling tabling>concentrated concentrated>dried tabling>failed "
    "failed>queued",
)
TIN_CONCENTRATE_ASSAY_CERTIFICATE = declare(
    "tin_concentrate_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r tin_grade_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
TIN_CONCENTRATE_SMELTER_CHARGE = declare(
    "tin_concentrate_smelter_charge",
    "planned,charged,smelted,tapped,failed",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r "
    "furnace_kind:enum:reverberatory|electric_arc|top_submerged_lance:r charge_grams:grams "
    "tapped_grams:grams smelting_cents:cents charged_on:date",
    transitions="planned>charged charged>smelted smelted>tapped charged>failed failed>planned",
)
TIN_CONCENTRATE_ORIGIN_DECLARATION = declare(
    "tin_concentrate_origin_declaration",
    "drafted,declared,verified,rejected",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r "
    "declaration_kind:enum:mine_origin|conflict_minerals|export_permit:r mine_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
TIN_CONCENTRATE_WAREHOUSE_RECEIPT = declare(
    "tin_concentrate_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r "
    "warehouse_name:text:r drum_count:count stored_weight_grams:grams storage_cents:cents "
    "received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
TIN_CONCENTRATE_DRUMMING_ORDER = declare(
    "tin_concentrate_drumming_order",
    "requested,filled,sealed,despatched,cancelled",
    "tin_concentrate_consignment:ref:tin_concentrate_consignment:r code:text:r drum_count:count "
    "drummed_grams:grams drumming_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
