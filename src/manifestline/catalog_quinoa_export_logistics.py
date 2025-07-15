"""Catalogue declarations: quinoa_export_logistics."""

from manifestline.declarations import declare

QUINOA_CONSIGNMENT = declare(
    "quinoa_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r seed_kind:enum:white|red|black|tricolor:r "
    "pack_kind:enum:bulk_bag|retail_pouch|foodservice_sack|flour_bag:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
QUINOA_HARVEST_LOT = declare(
    "quinoa_harvest_lot",
    "received,cleaned,desaponified,polished,rejected",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count harvest_grams:grams lot_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>desaponified "
        "desaponified>polished polished>rejected",
)
QUINOA_SAPONIN_WASH_BATCH = declare(
    "quinoa_saponin_wash_batch",
    "queued,washed,rinsed,dried,failed",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r "
    "wash_station_name:text:r batch_count:count washed_grams:grams "
    "washing_cents:cents washed_on:date",
    transitions="queued>washed queued>failed washed>rinsed rinsed>dried washed>failed",
)
QUINOA_MOISTURE_ASSAY = declare(
    "quinoa_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r moisture_bp:bp "
    "saponin_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
QUINOA_MILLING_RUN = declare(
    "quinoa_milling_run",
    "queued,milling,inspected,bagged,failed",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r "
    "grind_kind:enum:whole_seed|flour|flakes|puffed:r line_count:count "
    "milled_grams:grams milling_cents:cents milled_on:date",
    transitions="queued>milling milling>inspected inspected>bagged milling>failed failed>queued",
)
QUINOA_EXPORT_DECLARATION = declare(
    "quinoa_export_declaration",
    "drafted,declared,verified,rejected",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r "
    "declaration_kind:enum:origin|organic|gluten_free|phytosanitary:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
QUINOA_WAREHOUSE_RECEIPT = declare(
    "quinoa_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
QUINOA_PACKING_ORDER = declare(
    "quinoa_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "quinoa_consignment:ref:quinoa_consignment:r code:text:r bag_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
