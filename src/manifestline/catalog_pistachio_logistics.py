"""Catalogue declarations: pistachio_logistics."""

from manifestline.declarations import declare

PISTACHIO_CONSIGNMENT = declare(
    "pistachio_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:kerman|akbari|ahmad_aghaei|fandoghi:r "
    "format_kind:enum:inshell|kernel|roasted_salted:r pack_count:count freight_cents:cents "
    "ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
PISTACHIO_HARVEST_LOT = declare(
    "pistachio_harvest_lot",
    "picked,hulled,dried,sorted,rejected",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r orchard_name:text:r "
    "bin_count:count harvest_grams:grams lot_cents:cents picked_on:date",
    transitions="picked>hulled picked>rejected hulled>dried dried>sorted sorted>rejected",
)
PISTACHIO_AFLATOXIN_ASSAY = declare(
    "pistachio_aflatoxin_assay",
    "sampled,tested,passed,failed,retested",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r moisture_bp:bp "
    "contamination_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
PISTACHIO_ROASTING_BATCH = declare(
    "pistachio_roasting_batch",
    "queued,roasting,cooled,packed,failed",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r "
    "roast_kind:enum:dry_roast|oil_roast|raw:r salt_kind:enum:salted|unsalted|lemon_salted:r "
    "batch_grams:grams roasting_cents:cents roasted_on:date",
    transitions="queued>roasting roasting>cooled cooled>packed roasting>failed failed>queued",
)
PISTACHIO_KERNEL_SORTING_RUN = declare(
    "pistachio_kernel_sorting_run",
    "queued,sorting,graded,packed,held",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r sorter_name:text:r "
    "kernel_grams:grams shell_grams:grams sorting_cents:cents sorted_on:date",
    transitions="queued>sorting sorting>graded graded>packed sorting>held held>sorting",
)
PISTACHIO_EXPORT_DECLARATION = declare(
    "pistachio_export_declaration",
    "drafted,declared,verified,rejected",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r "
    "declaration_kind:enum:origin|phytosanitary|aflatoxin_screened:r orchard_count:count "
    "declaration_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
PISTACHIO_COLD_STORE_RECEIPT = declare(
    "pistachio_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r store_name:text:r "
    "pallet_count:count stored_weight_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
PISTACHIO_RETAIL_PACKING_ORDER = declare(
    "pistachio_retail_packing_order",
    "requested,filled,sealed,despatched,cancelled",
    "pistachio_consignment:ref:pistachio_consignment:r code:text:r "
    "pack_format:enum:pouch|jar|bulk_bag:r pack_count:count packed_grams:grams "
    "packing_cents:cents ordered_on:date",
    transitions="requested>filled requested>cancelled filled>sealed sealed>despatched",
)
