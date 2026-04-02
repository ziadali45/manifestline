"""Catalogue declarations: mango_export_logistics."""

from manifestline.declarations import declare

MANGO_CONSIGNMENT = declare(
    "mango_consignment",
    "contracted,treated,shipped,delivered,cancelled",
    "reference:text:r variety_kind:enum:alphonso|kent|keitt|ataulfo|tommy_atkins:r "
    "pack_kind:enum:carton|crate|tray_pack|foam_net:r carton_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>treated contracted>cancelled treated>shipped shipped>delivered",
)
MANGO_ORCHARD_LOT = declare(
    "mango_orchard_lot",
    "received,graded,accepted,rejected",
    "mango_consignment:ref:mango_consignment:r code:text:r orchard_name:text:r "
    "carton_count:count fruit_grams:grams fruit_cents:cents received_on:date",
    transitions="received>graded received>rejected graded>accepted accepted>rejected",
)
MANGO_DESAPPING_BATCH = declare(
    "mango_desapping_batch",
    "received,desapped,washed,drained,failed",
    "mango_consignment:ref:mango_consignment:r code:text:r rack_name:text:r "
    "rack_count:count drained_grams:grams desapping_cents:cents desapped_on:date",
    transitions="received>desapped received>failed desapped>washed washed>drained desapped>failed",
)
MANGO_BRIX_ASSAY = declare(
    "mango_brix_assay",
    "sampled,pulped,passed,failed,retested",
    "mango_consignment:ref:mango_consignment:r code:text:r brix_bp:bp firmness_bp:bp "
    "sample_count:count testing_cents:cents tested_on:date",
    transitions="sampled>pulped pulped>passed pulped>failed failed>retested "
    "retested>passed retested>failed",
)
MANGO_HOT_WATER_TREATMENT = declare(
    "mango_hot_water_treatment",
    "queued,immersed,cooled,dried,failed",
    "mango_consignment:ref:mango_consignment:r code:text:r "
    "treatment_kind:enum:hot_water|vapour_heat|irradiation|cold_treatment:r "
    "tank_count:count treated_grams:grams treatment_cents:cents treated_on:date",
    transitions="queued>immersed immersed>cooled cooled>dried immersed>failed failed>queued",
)
MANGO_EXPORT_CERTIFICATE = declare(
    "mango_export_certificate",
    "drafted,declared,verified,rejected",
    "mango_consignment:ref:mango_consignment:r code:text:r "
    "certificate_kind:enum:origin|phytosanitary|fruit_fly_free|pesticide_residue:r "
    "orchard_count:count certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
MANGO_COLD_STORE_RECEIPT = declare(
    "mango_cold_store_receipt",
    "expected,received,chilled,released,damaged",
    "mango_consignment:ref:mango_consignment:r code:text:r store_name:text:r "
    "carton_count:count chilled_fruit_grams:grams chilling_cents:cents received_on:date",
    transitions="expected>received received>chilled chilled>released received>damaged "
    "damaged>chilled",
)
MANGO_CARTON_PACKING_ORDER = declare(
    "mango_carton_packing_order",
    "requested,lined,filled,sealed,despatched,cancelled",
    "mango_consignment:ref:mango_consignment:r code:text:r carton_count:count "
    "packed_fruit_grams:grams packing_cents:cents ordered_on:date",
    transitions="requested>lined requested>cancelled lined>filled filled>sealed sealed>despatched",
)
