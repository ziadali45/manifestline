"""Catalogue declarations: chickpea_trade_logistics."""

from manifestline.declarations import declare

CHICKPEA_CONSIGNMENT = declare(
    "chickpea_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r chickpea_kind:enum:kabuli|desi|green|black:r "
    "pack_kind:enum:bulk_bag|retail_pouch|flour_bag|foodservice_sack:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
CHICKPEA_HARVEST_LOT = declare(
    "chickpea_harvest_lot",
    "received,cleaned,graded,polished,rejected",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r "
    "supplier_name:text:r bag_count:count harvest_grams:grams lot_cents:cents "
    "received_on:date",
    transitions="received>cleaned received>rejected cleaned>graded graded>polished "
        "polished>rejected",
)
CHICKPEA_DESKINNING_BATCH = declare(
    "chickpea_deskinning_batch",
    "queued,soaked,deskinned,dried,failed",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r plant_name:text:r "
    "batch_count:count deskinned_grams:grams deskinning_cents:cents "
    "deskinned_on:date",
    transitions="queued>soaked queued>failed soaked>deskinned deskinned>dried soaked>failed",
)
CHICKPEA_MOISTURE_ASSAY = declare(
    "chickpea_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r moisture_bp:bp "
    "damaged_seed_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
CHICKPEA_FLOUR_MILLING_RUN = declare(
    "chickpea_flour_milling_run",
    "queued,milling,inspected,bagged,failed",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r "
    "grind_kind:enum:besan|coarse|fine|whole:r mill_count:count milled_grams:grams "
    "milling_cents:cents milled_on:date",
    transitions="queued>milling milling>inspected inspected>bagged milling>failed failed>queued",
)
CHICKPEA_TRADE_DECLARATION = declare(
    "chickpea_trade_declaration",
    "drafted,declared,verified,rejected",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|protein_content|non_gmo:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
CHICKPEA_WAREHOUSE_RECEIPT = declare(
    "chickpea_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r "
    "warehouse_name:text:r bag_count:count stored_weight_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
CHICKPEA_PACKING_ORDER = declare(
    "chickpea_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "chickpea_consignment:ref:chickpea_consignment:r code:text:r bag_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
