"""Catalogue declarations: soybean_trade_logistics."""

from manifestline.declarations import declare

SOYBEAN_CONSIGNMENT = declare(
    "soybean_consignment",
    "contracted,bagged,shipped,delivered,cancelled",
    "reference:text:r soybean_kind:enum:yellow|black|edamame|high_protein:r "
    "format_kind:enum:bulk_bag|container_bag|meal_bag|retail_pouch:r "
    "bag_count:count freight_cents:cents ship_on:date",
    transitions="contracted>bagged contracted>cancelled bagged>shipped shipped>delivered",
)
SOYBEAN_HARVEST_LOT = declare(
    "soybean_harvest_lot",
    "received,cleaned,dried,graded,rejected",
    "soybean_consignment:ref:soybean_consignment:r code:text:r supplier_name:text:r "
    "bag_count:count harvest_grams:grams lot_cents:cents received_on:date",
    transitions="received>cleaned received>rejected cleaned>dried dried>graded graded>rejected",
)
SOYBEAN_DRYING_BATCH = declare(
    "soybean_drying_batch",
    "queued,drying,cooled,binned,failed",
    "soybean_consignment:ref:soybean_consignment:r code:text:r dryer_name:text:r "
    "batch_count:count dried_grams:grams drying_cents:cents dried_on:date",
    transitions="queued>drying queued>failed drying>cooled cooled>binned drying>failed",
)
SOYBEAN_PROTEIN_ASSAY = declare(
    "soybean_protein_assay",
    "sampled,tested,passed,failed,retested",
    "soybean_consignment:ref:soybean_consignment:r code:text:r protein_bp:bp "
    "moisture_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested "
        "retested>passed retested>failed",
)
SOYBEAN_CRUSHING_RUN = declare(
    "soybean_crushing_run",
    "queued,crushing,inspected,bagged,failed",
    "soybean_consignment:ref:soybean_consignment:r code:text:r "
    "crush_kind:enum:meal|oil|full_fat|lecithin:r press_count:count "
    "crushed_grams:grams crushing_cents:cents crushed_on:date",
    transitions="queued>crushing crushing>inspected inspected>bagged crushing>failed failed>queued",
)
SOYBEAN_TRADE_DECLARATION = declare(
    "soybean_trade_declaration",
    "drafted,declared,verified,rejected",
    "soybean_consignment:ref:soybean_consignment:r code:text:r "
    "declaration_kind:enum:origin|non_gmo|phytosanitary|protein_content:r "
    "farm_count:count declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SOYBEAN_WAREHOUSE_RECEIPT = declare(
    "soybean_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "soybean_consignment:ref:soybean_consignment:r code:text:r "
    "warehouse_name:text:r bag_count:count stored_weight_grams:grams "
    "storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SOYBEAN_BAGGING_ORDER = declare(
    "soybean_bagging_order",
    "requested,filled,sealed,despatched,cancelled",
    "soybean_consignment:ref:soybean_consignment:r code:text:r bag_count:count "
    "bagged_grams:grams bagging_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
