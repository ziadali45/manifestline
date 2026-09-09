"""Catalogue declarations: pineapple_export_logistics."""

from manifestline.declarations import declare

PINEAPPLE_CONSIGNMENT = declare(
    "pineapple_consignment",
    "contracted,crowned,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:md2|smooth_cayenne|queen|red_spanish|perola:r "
    "pack_kind:enum:carton|crate|tray_pack|bulk_bin:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>crowned contracted>cancelled crowned>shipped shipped>delivered",
)
PINEAPPLE_FIELD_LOT = declare(
    "pineapple_field_lot",
    "received,graded,accepted,rejected",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r field_name:text:r "
    "carton_count:count fruit_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
PINEAPPLE_WAXING_BATCH = declare(
    "pineapple_waxing_batch",
    "received,washed,waxed,polished,failed",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r line_name:text:r "
    "line_count:count polished_grams:grams waxing_cents:cents waxed_on:date",
    transitions="received>washed received>failed washed>waxed waxed>polished washed>failed",
)
PINEAPPLE_BRIX_ASSAY = declare(
    "pineapple_brix_assay",
    "sampled,cored,passed,failed,retested",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r brix_bp:bp "
    "translucency_bp:bp sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>cored cored>passed cored>failed failed>retested "
    "retested>passed retested>failed",
)
PINEAPPLE_CROWN_TRIMMING_RUN = declare(
    "pineapple_crown_trimming_run",
    "queued,trimming,sorted,graded,failed",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r "
    "trim_kind:enum:crown_on|crown_off|crown_trimmed|leaf_stripped:r bench_count:count "
    "trimmed_grams:grams trimming_cents:cents trimmed_on:date",
    transitions="queued>trimming trimming>sorted sorted>graded trimming>failed failed>queued",
)
PINEAPPLE_EXPORT_CERTIFICATE = declare(
    "pineapple_export_certificate",
    "drafted,declared,verified,rejected",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|pesticide_residue|fairtrade:r "
    "field_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
PINEAPPLE_COLD_STORE_RECEIPT = declare(
    "pineapple_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r store_name:text:r "
    "carton_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
PINEAPPLE_CARTON_PACKING_ORDER = declare(
    "pineapple_carton_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "pineapple_consignment:ref:pineapple_consignment:r code:text:r carton_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
