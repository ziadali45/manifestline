"""Catalogue declarations: molybdenum_logistics."""

from manifestline.declarations import declare

MOLYBDENUM_CONSIGNMENT = declare(
    "molybdenum_consignment",
    "contracted,drummed,shipped,delivered,cancelled",
    "reference:text:r "
    "product_kind:enum:molybdenite_concentrate|molybdenum_oxide|ferromolybdenum|"
    "ammonium_molybdate:r "
    "destination_kind:enum:roaster|steel_mill|chemical_plant|trader_warehouse:r drum_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>drummed contracted>cancelled drummed>shipped shipped>delivered",
)
MOLYBDENITE_CONCENTRATE_LOT = declare(
    "molybdenite_concentrate_lot",
    "received,floated,dried,loaded,rejected",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r mine_name:text:r "
    "drum_count:count concentrate_grams:grams lot_cents:cents received_on:date",
    transitions="received>floated received>rejected floated>dried dried>loaded",
)
MOLYBDENUM_ROASTING_RUN = declare(
    "molybdenum_roasting_run",
    "planned,roasting,cooled,screened,failed",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r "
    "roaster_kind:enum:multiple_hearth|fluidised_bed|rotary_kiln:r roaster_count:count "
    "oxide_grams:grams roasting_cents:cents run_on:date",
    transitions="planned>roasting roasting>cooled cooled>screened roasting>failed failed>planned",
)
MOLYBDENUM_ASSAY_CERTIFICATE = declare(
    "molybdenum_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r molybdenum_grade_bp:bp "
    "rhenium_bp:bp sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
MOLYBDENUM_FERROALLOY_CAST = declare(
    "molybdenum_ferroalloy_cast",
    "planned,melted,cast,crushed,failed",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r "
    "furnace_kind:enum:aluminothermic|electric_arc:r ingot_count:count cast_grams:grams "
    "casting_cents:cents cast_on:date",
    transitions="planned>melted melted>cast cast>crushed melted>failed failed>planned",
)
MOLYBDENUM_EXPORT_DECLARATION = declare(
    "molybdenum_export_declaration",
    "drafted,declared,verified,rejected",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r "
    "declaration_kind:enum:origin|export_permit|radiation_free:r mine_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
MOLYBDENUM_WAREHOUSE_RECEIPT = declare(
    "molybdenum_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r warehouse_name:text:r "
    "drum_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
MOLYBDENUM_DRUMMING_ORDER = declare(
    "molybdenum_drumming_order",
    "requested,filled,sealed,despatched,cancelled",
    "molybdenum_consignment:ref:molybdenum_consignment:r code:text:r drum_count:count "
    "drummed_grams:grams drumming_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
