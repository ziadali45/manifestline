"""Catalogue declarations: lentil_trade_logistics."""

from manifestline.declarations import declare

LENTIL_CONSIGNMENT = declare(
    "lentil_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r lentil_kind:enum:red|green|brown|beluga|puy:r "
    "pack_kind:enum:bulk_bag|retail_pouch|split_bag|foodservice_sack:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
LENTIL_HARVEST_LOT = declare(
    "lentil_harvest_lot",
    "received,cleaned,split,polished,rejected",
    "lentil_consignment:ref:lentil_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count harvest_grams:grams lot_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>split split>polished polished>rejected",
)
LENTIL_SPLITTING_BATCH = declare(
    "lentil_splitting_batch",
    "queued,dehulled,split,graded,failed",
    "lentil_consignment:ref:lentil_consignment:r code:text:r plant_name:text:r "
    "batch_count:count split_grams:grams splitting_cents:cents split_on:date",
    transitions="queued>dehulled queued>failed dehulled>split split>graded dehulled>failed",
)
LENTIL_MOISTURE_ASSAY = declare(
    "lentil_moisture_assay",
    "sampled,tested,passed,failed,retested",
    "lentil_consignment:ref:lentil_consignment:r code:text:r moisture_bp:bp "
    "foreign_matter_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
LENTIL_COLOUR_SORTING_RUN = declare(
    "lentil_colour_sorting_run",
    "queued,sorting,inspected,binned,failed",
    "lentil_consignment:ref:lentil_consignment:r code:text:r "
    "sort_kind:enum:optical|gravity|screen|hand:r sorter_count:count "
    "sorted_grams:grams sorting_cents:cents sorted_on:date",
    transitions="queued>sorting sorting>inspected inspected>binned sorting>failed failed>queued",
)
LENTIL_TRADE_DECLARATION = declare(
    "lentil_trade_declaration",
    "drafted,declared,verified,rejected",
    "lentil_consignment:ref:lentil_consignment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|protein_content|non_gmo:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
LENTIL_WAREHOUSE_RECEIPT = declare(
    "lentil_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "lentil_consignment:ref:lentil_consignment:r code:text:r warehouse_name:text:r "
    "bag_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
LENTIL_PACKING_ORDER = declare(
    "lentil_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "lentil_consignment:ref:lentil_consignment:r code:text:r bag_count:count "
    "packed_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
