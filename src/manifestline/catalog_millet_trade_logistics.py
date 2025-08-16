"""Catalogue declarations: millet_trade_logistics."""

from manifestline.declarations import declare

MILLET_CONSIGNMENT = declare(
    "millet_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r millet_kind:enum:pearl|finger|foxtail|proso:r "
    "pack_kind:enum:bulk_bag|retail_pouch|flour_bag|foodservice_sack:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
MILLET_HARVEST_LOT = declare(
    "millet_harvest_lot",
    "received,cleaned,dehulled,polished,rejected",
    "millet_consignment:ref:millet_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count harvest_grams:grams lot_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>dehulled dehulled>polished "
        "polished>rejected",
)
MILLET_DEHULLING_BATCH = declare(
    "millet_dehulling_batch",
    "queued,dehulled,winnowed,dried,failed",
    "millet_consignment:ref:millet_consignment:r code:text:r plant_name:text:r "
    "batch_count:count dehulled_grams:grams dehulling_cents:cents dehulled_on:date",
    transitions="queued>dehulled queued>failed dehulled>winnowed winnowed>dried dehulled>failed",
)
MILLET_MOISTURE_ASSAY = declare(
    "millet_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "millet_consignment:ref:millet_consignment:r code:text:r moisture_bp:bp "
    "foreign_matter_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
MILLET_MILLING_RUN = declare(
    "millet_milling_run",
    "queued,milling,inspected,bagged,failed",
    "millet_consignment:ref:millet_consignment:r code:text:r "
    "grind_kind:enum:flour|meal|grits|whole:r mill_count:count milled_grams:grams "
    "milling_cents:cents milled_on:date",
    transitions="queued>milling milling>inspected inspected>bagged milling>failed failed>queued",
)
MILLET_TRADE_DECLARATION = declare(
    "millet_trade_declaration",
    "drafted,declared,verified,rejected",
    "millet_consignment:ref:millet_consignment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|gluten_free|non_gmo:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
MILLET_WAREHOUSE_RECEIPT = declare(
    "millet_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "millet_consignment:ref:millet_consignment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
MILLET_PACKING_ORDER = declare(
    "millet_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "millet_consignment:ref:millet_consignment:r code:text:r bag_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
