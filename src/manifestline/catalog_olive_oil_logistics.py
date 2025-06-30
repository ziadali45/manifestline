"""Catalogue declarations: olive_oil_logistics."""

from manifestline.declarations import declare

OLIVE_OIL_CONSIGNMENT = declare(
    "olive_oil_consignment",
    "contracted,bottled,shipped,delivered,cancelled",
    "reference:text:r oil_grade:enum:extra_virgin|virgin|refined|pomace:r "
    "harvest_kind:enum:early|mid|late:r bottle_count:count freight_cents:cents ship_on:date",
    transitions="contracted>bottled contracted>cancelled bottled>shipped shipped>delivered",
)
OLIVE_PRESSING_BATCH = declare(
    "olive_pressing_batch",
    "queued,crushed,pressed,settled,failed",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r mill_name:text:r "
    "olive_grams:grams oil_grams:grams pressing_cents:cents pressed_on:date",
    transitions="queued>crushed crushed>pressed pressed>settled crushed>failed failed>queued",
)
OLIVE_OIL_ACIDITY_ASSAY = declare(
    "olive_oil_acidity_assay",
    "sampled,tested,passed,failed,retested",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r free_acidity_bp:bp "
    "oxidation_bp:bp sample_count:count assay_cents:cents tested_on:date",
    transitions="sampled>tested tested>passed tested>failed failed>retested retested>passed "
    "retested>failed",
)
OLIVE_OIL_TANK_STORAGE = declare(
    "olive_oil_tank_storage",
    "expected,filled,stored,drawn,contaminated",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r tank_name:text:r "
    "tank_count:count stored_grams:grams storage_cents:cents filled_on:date",
    transitions="expected>filled filled>stored stored>drawn filled>contaminated "
    "contaminated>stored",
)
OLIVE_OIL_BOTTLING_RUN = declare(
    "olive_oil_bottling_run",
    "queued,filling,capped,labelled,failed",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r "
    "bottle_format:enum:glass_bottle|tin|bag_in_box:r bottle_count:count filled_grams:grams "
    "bottling_cents:cents bottled_on:date",
    transitions="queued>filling filling>capped capped>labelled filling>failed failed>queued",
)
OLIVE_OIL_ORIGIN_CERTIFICATE = declare(
    "olive_oil_origin_certificate",
    "drafted,submitted,verified,rejected",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r "
    "certification_kind:enum:protected_origin|organic|conventional:r appellation_name:text:r "
    "grove_count:count certificate_cents:cents certified_on:date",
    transitions="drafted>submitted submitted>verified submitted>rejected",
)
OLIVE_OIL_BLENDING_ORDER = declare(
    "olive_oil_blending_order",
    "planned,blended,rested,approved,cancelled",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r "
    "blend_kind:enum:single_estate|regional_blend|varietal_blend:r component_count:count "
    "blended_grams:grams blending_cents:cents blended_on:date",
    transitions="planned>blended planned>cancelled blended>rested rested>approved",
)
OLIVE_OIL_EXPORT_CASE_LOT = declare(
    "olive_oil_export_case_lot",
    "assembled,packed,sealed,shipped,rejected",
    "olive_oil_consignment:ref:olive_oil_consignment:r code:text:r "
    "case_format:enum:cardboard_case|wooden_crate|display_case:r case_count:count "
    "packed_grams:grams packing_cents:cents packed_on:date",
    transitions="assembled>packed assembled>rejected packed>sealed sealed>shipped packed>rejected",
)
