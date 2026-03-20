"""Catalogue declarations: sorghum_trade_logistics."""

from manifestline.declarations import declare

SORGHUM_CONSIGNMENT = declare(
    "sorghum_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r sorghum_kind:enum:red|white|brown|black:r "
    "pack_kind:enum:bulk_bag|retail_pouch|flour_bag|feed_bag:r bag_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
SORGHUM_HARVEST_LOT = declare(
    "sorghum_harvest_lot",
    "received,cleaned,graded,polished,rejected",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count harvest_grams:grams lot_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>graded graded>polished "
        "polished>rejected",
)
SORGHUM_DEHULLING_BATCH = declare(
    "sorghum_dehulling_batch",
    "queued,dehulled,polished,dried,failed",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r plant_name:text:r "
    "batch_count:count dehulled_grams:grams dehulling_cents:cents dehulled_on:date",
    transitions="queued>dehulled queued>failed dehulled>polished polished>dried dehulled>failed",
)
SORGHUM_TANNIN_ASSAY = declare(
    "sorghum_tannin_assay",
    "sampled,tested,passed,failed,retested",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r tannin_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
SORGHUM_MILLING_RUN = declare(
    "sorghum_milling_run",
    "queued,milling,inspected,bagged,failed",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r "
    "grind_kind:enum:flour|meal|grits|whole:r mill_count:count milled_grams:grams "
    "milling_cents:cents milled_on:date",
    transitions="queued>milling milling>inspected inspected>bagged milling>failed failed>queued",
)
SORGHUM_TRADE_DECLARATION = declare(
    "sorghum_trade_declaration",
    "drafted,declared,verified,rejected",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|tannin_content|non_gmo:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SORGHUM_WAREHOUSE_RECEIPT = declare(
    "sorghum_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r "
    "warehouse_name:text:r bag_count:count stored_weight_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SORGHUM_PACKING_ORDER = declare(
    "sorghum_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "sorghum_consignment:ref:sorghum_consignment:r code:text:r bag_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
