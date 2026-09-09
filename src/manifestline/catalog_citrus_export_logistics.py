"""Catalogue declarations: citrus_export_logistics."""

from manifestline.declarations import declare

CITRUS_CONSIGNMENT = declare(
    "citrus_consignment",
    "contracted,waxed,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:navel_orange|valencia|lemon|grapefruit|mandarin:r "
    "pack_kind:enum:carton|bin|mesh_bag|tray_pack:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>waxed contracted>cancelled waxed>shipped shipped>delivered",
)
CITRUS_GROVE_LOT = declare(
    "citrus_grove_lot",
    "received,graded,accepted,rejected",
    "citrus_consignment:ref:citrus_consignment:r code:text:r grove_name:text:r "
    "carton_count:count fruit_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
CITRUS_DEGREESING_BATCH = declare(
    "citrus_degreening_batch",
    "received,degreened,washed,polished,failed",
    "citrus_consignment:ref:citrus_consignment:r code:text:r line_name:text:r "
    "line_count:count washed_grams:grams degreening_cents:cents degreened_on:date",
    transitions="received>degreened received>failed degreened>washed washed>polished "
    "degreened>failed",
)
CITRUS_BRIX_ASSAY = declare(
    "citrus_brix_assay",
    "sampled,juiced,passed,failed,retested",
    "citrus_consignment:ref:citrus_consignment:r code:text:r brix_bp:bp acid_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>juiced juiced>passed juiced>failed failed>retested "
    "retested>passed retested>failed",
)
CITRUS_WAXING_RUN = declare(
    "citrus_waxing_run",
    "queued,waxing,dried,buffed,failed",
    "citrus_consignment:ref:citrus_consignment:r code:text:r "
    "wax_kind:enum:carnauba|shellac|polyethylene|natural:r brush_count:count "
    "waxed_grams:grams waxing_cents:cents waxed_on:date",
    transitions="queued>waxing waxing>dried dried>buffed waxing>failed failed>queued",
)
CITRUS_EXPORT_CERTIFICATE = declare(
    "citrus_export_certificate",
    "drafted,declared,verified,rejected",
    "citrus_consignment:ref:citrus_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|canker_free|cold_treatment:r "
    "grove_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
CITRUS_COLD_STORE_RECEIPT = declare(
    "citrus_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "citrus_consignment:ref:citrus_consignment:r code:text:r store_name:text:r "
    "carton_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
CITRUS_CARTON_PACKING_ORDER = declare(
    "citrus_carton_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "citrus_consignment:ref:citrus_consignment:r code:text:r carton_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
