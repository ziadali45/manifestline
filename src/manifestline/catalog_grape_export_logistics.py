"""Catalogue declarations: grape_export_logistics."""

from manifestline.declarations import declare

GRAPE_CONSIGNMENT = declare(
    "grape_consignment",
    "contracted,cooled,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:thompson|crimson|flame|autumn_crisp|red_globe:r "
    "pack_kind:enum:carton|clamshell|bag_liner|tray_pack:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>cooled contracted>cancelled cooled>shipped shipped>delivered",
)
GRAPE_VINEYARD_LOT = declare(
    "grape_vineyard_lot",
    "received,graded,accepted,rejected",
    "grape_consignment:ref:grape_consignment:r code:text:r vineyard_name:text:r "
    "carton_count:count bunch_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
GRAPE_TRIMMING_BATCH = declare(
    "grape_trimming_batch",
    "received,trimmed,sorted,clustered,failed",
    "grape_consignment:ref:grape_consignment:r code:text:r bench_name:text:r "
    "bench_count:count cluster_grams:grams trimming_cents:cents trimmed_on:date",
    transitions="received>trimmed received>failed trimmed>sorted sorted>clustered trimmed>failed",
)
GRAPE_BRIX_ASSAY = declare(
    "grape_brix_assay",
    "sampled,crushed,passed,failed,retested",
    "grape_consignment:ref:grape_consignment:r code:text:r brix_bp:bp acid_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>crushed crushed>passed crushed>failed failed>retested "
    "retested>passed retested>failed",
)
GRAPE_SULPHUR_FUMIGATION_RUN = declare(
    "grape_sulphur_fumigation_run",
    "queued,fumigating,vented,cooled,failed",
    "grape_consignment:ref:grape_consignment:r code:text:r "
    "fumigation_kind:enum:sulphur_dioxide|ozone|cold_treatment|modified_atmosphere:r "
    "chamber_count:count fumigated_grams:grams fumigation_cents:cents fumigated_on:date",
    transitions="queued>fumigating fumigating>vented vented>cooled fumigating>failed failed>queued",
)
GRAPE_EXPORT_CERTIFICATE = declare(
    "grape_export_certificate",
    "drafted,declared,verified,rejected",
    "grape_consignment:ref:grape_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|pesticide_residue|organic:r "
    "vineyard_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
GRAPE_COLD_STORE_RECEIPT = declare(
    "grape_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "grape_consignment:ref:grape_consignment:r code:text:r store_name:text:r "
    "carton_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
GRAPE_CARTON_PACKING_ORDER = declare(
    "grape_carton_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "grape_consignment:ref:grape_consignment:r code:text:r carton_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
