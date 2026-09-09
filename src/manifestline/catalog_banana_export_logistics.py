"""Catalogue declarations: banana_export_logistics."""

from manifestline.declarations import declare

BANANA_CONSIGNMENT = declare(
    "banana_consignment",
    "contracted,packed,shipped,delivered,cancelled",
    "reference:text:r "
    "cultivar_kind:enum:cavendish|plantain|red_banana|burro|lady_finger:r "
    "pack_kind:enum:carton|crate|bag_liner|tray_pack:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>packed contracted>cancelled packed>shipped shipped>delivered",
)
BANANA_PLANTATION_LOT = declare(
    "banana_plantation_lot",
    "received,graded,accepted,rejected",
    "banana_consignment:ref:banana_consignment:r code:text:r plantation_name:text:r "
    "carton_count:count bunch_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
BANANA_DEHANDING_BATCH = declare(
    "banana_dehanding_batch",
    "received,dehanded,washed,clustered,failed",
    "banana_consignment:ref:banana_consignment:r code:text:r tank_name:text:r "
    "tank_count:count cluster_grams:grams dehanding_cents:cents dehanded_on:date",
    transitions="received>dehanded received>failed dehanded>washed washed>clustered "
    "dehanded>failed",
)
BANANA_RIPENESS_ASSAY = declare(
    "banana_ripeness_assay",
    "sampled,measured,passed,failed,retested",
    "banana_consignment:ref:banana_consignment:r code:text:r starch_bp:bp firmness_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>measured measured>passed measured>failed failed>retested "
    "retested>passed retested>failed",
)
BANANA_FUNGICIDE_TREATMENT = declare(
    "banana_fungicide_treatment",
    "queued,treating,drained,dried,failed",
    "banana_consignment:ref:banana_consignment:r code:text:r "
    "treatment_kind:enum:thiabendazole|imazalil|hot_water|biological:r dip_count:count "
    "treated_grams:grams treatment_cents:cents treated_on:date",
    transitions="queued>treating treating>drained drained>dried treating>failed failed>queued",
)
BANANA_EXPORT_CERTIFICATE = declare(
    "banana_export_certificate",
    "drafted,declared,verified,rejected",
    "banana_consignment:ref:banana_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|pesticide_residue|fairtrade:r "
    "plantation_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
BANANA_COLD_STORE_RECEIPT = declare(
    "banana_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "banana_consignment:ref:banana_consignment:r code:text:r store_name:text:r "
    "carton_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
BANANA_CARTON_PACKING_ORDER = declare(
    "banana_carton_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "banana_consignment:ref:banana_consignment:r code:text:r carton_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
