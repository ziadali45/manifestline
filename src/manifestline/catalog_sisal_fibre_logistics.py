"""Catalogue declarations: sisal_fibre_logistics."""

from manifestline.declarations import declare

SISAL_CONSIGNMENT = declare(
    "sisal_consignment",
    "contracted,graded,shipped,delivered,cancelled",
    "reference:text:r grade_kind:enum:ug|ssug|tow_1|tow_2:r "
    "output_kind:enum:baler_twine|rope|buffing_cloth|carpet_yarn:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>graded contracted>cancelled graded>shipped shipped>delivered",
)
SISAL_LEAF_LOT = declare(
    "sisal_leaf_lot",
    "received,decorticated,brushed,rejected",
    "sisal_consignment:ref:sisal_consignment:r code:text:r estate_name:text:r "
    "bale_count:count leaf_grams:grams leaf_cents:cents received_on:date",
    transitions="received>decorticated received>rejected decorticated>brushed brushed>rejected",
)
SISAL_DECORTICATION_BATCH = declare(
    "sisal_decortication_batch",
    "queued,feeding,washed,dried,failed",
    "sisal_consignment:ref:sisal_consignment:r code:text:r raspador_name:text:r "
    "leaf_bundle_count:count washed_fibre_grams:grams raspador_cents:cents washed_on:date",
    transitions="queued>feeding feeding>washed washed>dried feeding>failed failed>queued",
)
SISAL_TENSILE_ASSAY = declare(
    "sisal_tensile_assay",
    "sampled,clamped,passed,failed,retested",
    "sisal_consignment:ref:sisal_consignment:r code:text:r elongation_bp:bp moisture_bp:bp "
    "sample_count:count tensile_cents:cents tested_on:date",
    transitions="sampled>clamped clamped>passed clamped>failed failed>retested "
    "retested>passed retested>failed",
)
SISAL_TWISTING_RUN = declare(
    "sisal_twisting_run",
    "queued,twisting,plied,wound,failed",
    "sisal_consignment:ref:sisal_consignment:r code:text:r "
    "twist_kind:enum:single|two_ply|three_ply|baler:r spindle_count:count "
    "twisted_grams:grams twisting_cents:cents twisted_on:date",
    transitions="queued>twisting twisting>plied plied>wound twisting>failed failed>queued",
)
SISAL_EXPORT_CERTIFICATE = declare(
    "sisal_export_certificate",
    "drafted,declared,verified,rejected",
    "sisal_consignment:ref:sisal_consignment:r code:text:r "
    "certificate_kind:enum:origin|grade|phytosanitary:r estate_count:count "
    "certificate_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
SISAL_WAREHOUSE_RECEIPT = declare(
    "sisal_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "sisal_consignment:ref:sisal_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_sisal_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
SISAL_BALE_PRESSING_ORDER = declare(
    "sisal_bale_pressing_order",
    "requested,pressed,hooped,despatched,cancelled",
    "sisal_consignment:ref:sisal_consignment:r code:text:r bale_count:count "
    "pressed_sisal_grams:grams pressing_cents:cents ordered_on:date",
    transitions="requested>pressed requested>cancelled pressed>hooped hooped>despatched",
)
