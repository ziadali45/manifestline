"""Catalogue declarations: vanadium_logistics."""

from manifestline.declarations import declare

VANADIUM_CONSIGNMENT = declare(
    "vanadium_consignment",
    "contracted,drummed,shipped,delivered,cancelled",
    "reference:text:r "
    "product_kind:enum:ferrovanadium|vanadium_pentoxide|vanadium_slag|ammonium_metavanadate:r "
    "destination_kind:enum:steel_mill|redox_battery_plant|catalyst_maker|trader_warehouse:r "
    "drum_count:count freight_cents:cents ship_on:date",
    transitions="contracted>drummed contracted>cancelled drummed>shipped shipped>delivered",
)
VANADIUM_SLAG_LOT = declare(
    "vanadium_slag_lot",
    "received,crushed,roasted,loaded,rejected",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r steelworks_name:text:r "
    "drum_count:count slag_grams:grams lot_cents:cents received_on:date",
    transitions="received>crushed received>rejected crushed>roasted roasted>loaded",
)
VANADIUM_SALT_ROAST_BATCH = declare(
    "vanadium_salt_roast_batch",
    "planned,roasting,leached,precipitated,failed",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r "
    "roast_kind:enum:salt_roast|lime_roast|direct_leach:r kiln_count:count leached_grams:grams "
    "roasting_cents:cents run_on:date",
    transitions="planned>roasting roasting>leached leached>precipitated roasting>failed "
    "failed>planned",
)
VANADIUM_ASSAY_CERTIFICATE = declare(
    "vanadium_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r v2o5_grade_bp:bp phosphorus_bp:bp "
    "sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
VANADIUM_FERROALLOY_CAST = declare(
    "vanadium_ferroalloy_cast",
    "planned,melted,cast,crushed,failed",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r grade_kind:enum:fev50|fev80:r "
    "ingot_count:count cast_grams:grams casting_cents:cents cast_on:date",
    transitions="planned>melted melted>cast cast>crushed melted>failed failed>planned",
)
VANADIUM_HAZARD_DECLARATION = declare(
    "vanadium_hazard_declaration",
    "drafted,declared,verified,rejected",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r "
    "hazard_class:enum:toxic|oxidising|environmental_hazard:r document_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
VANADIUM_BONDED_WAREHOUSE_RECEIPT = declare(
    "vanadium_bonded_warehouse_receipt",
    "expected,received,stored,released,contaminated",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r warehouse_name:text:r "
    "drum_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>contaminated "
    "contaminated>stored",
)
VANADIUM_DRUMMING_ORDER = declare(
    "vanadium_drumming_order",
    "requested,filled,sealed,despatched,cancelled",
    "vanadium_consignment:ref:vanadium_consignment:r code:text:r drum_count:count "
    "drummed_grams:grams drumming_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
