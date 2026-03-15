"""Catalogue declarations: tungsten_logistics."""

from manifestline.declarations import declare

TUNGSTEN_CONSIGNMENT = declare(
    "tungsten_consignment",
    "contracted,drummed,shipped,delivered,cancelled",
    "reference:text:r concentrate_kind:enum:scheelite|wolframite|ferberite|hubnerite:r "
    "destination_kind:enum:apt_plant|ferrotungsten_plant|carbide_maker|trader_warehouse:r "
    "drum_count:count freight_cents:cents ship_on:date",
    transitions="contracted>drummed contracted>cancelled drummed>shipped shipped>delivered",
)
TUNGSTEN_CONCENTRATE_LOT = declare(
    "tungsten_concentrate_lot",
    "received,upgraded,drummed,loaded,rejected",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r mine_name:text:r drum_count:count "
    "concentrate_grams:grams lot_cents:cents received_on:date",
    transitions="received>upgraded received>rejected upgraded>drummed drummed>loaded",
)
TUNGSTEN_GRAVITY_SEPARATION_RUN = declare(
    "tungsten_gravity_separation_run",
    "queued,jigging,tabling,concentrated,failed",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r "
    "separation_kind:enum:jig|shaking_table|magnetic:r separator_count:count recovered_grams:grams "
    "separation_cents:cents run_on:date",
    transitions="queued>jigging jigging>tabling tabling>concentrated jigging>failed failed>queued",
)
TUNGSTEN_ASSAY_CERTIFICATE = declare(
    "tungsten_assay_certificate",
    "sampled,assayed,passed,failed,umpired",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r wo3_grade_bp:bp phosphorus_bp:bp "
    "sample_count:count assay_cents:cents assayed_on:date",
    transitions="sampled>assayed assayed>passed assayed>failed failed>umpired umpired>passed "
    "umpired>failed",
)
TUNGSTEN_APT_CONVERSION_BATCH = declare(
    "tungsten_apt_conversion_batch",
    "planned,digested,crystallised,dried,failed",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r "
    "process_kind:enum:autoclave|soda_roast|acid_digest:r reactor_count:count apt_grams:grams "
    "conversion_cents:cents run_on:date",
    transitions="planned>digested digested>crystallised crystallised>dried digested>failed "
    "failed>planned",
)
TUNGSTEN_CONFLICT_MINERALS_DECLARATION = declare(
    "tungsten_conflict_minerals_declaration",
    "drafted,declared,verified,rejected",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r "
    "declaration_kind:enum:conflict_minerals|mine_origin|export_permit:r mine_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
TUNGSTEN_WAREHOUSE_RECEIPT = declare(
    "tungsten_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r warehouse_name:text:r "
    "drum_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
TUNGSTEN_DRUMMING_ORDER = declare(
    "tungsten_drumming_order",
    "requested,filled,sealed,despatched,cancelled",
    "tungsten_consignment:ref:tungsten_consignment:r code:text:r drum_count:count "
    "drummed_grams:grams drumming_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
