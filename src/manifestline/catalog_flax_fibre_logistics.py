"""Catalogue declarations: flax_fibre_logistics."""

from manifestline.declarations import declare

FLAX_CONSIGNMENT = declare(
    "flax_consignment",
    "contracted,scotched,shipped,delivered,cancelled",
    "reference:text:r retting_kind:enum:dew_retted|water_retted|enzyme_retted:r "
    "output_kind:enum:linen_yarn|tow|insulation|composite:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>scotched contracted>cancelled scotched>shipped shipped>delivered",
)
FLAX_STRAW_LOT = declare(
    "flax_straw_lot",
    "received,retted,scotched,rejected",
    "flax_consignment:ref:flax_consignment:r code:text:r grower_name:text:r "
    "bale_count:count straw_grams:grams straw_cents:cents received_on:date",
    transitions="received>retted received>rejected retted>scotched scotched>rejected",
)
FLAX_RETTING_BATCH = declare(
    "flax_retting_batch",
    "spread,dew_retted,turned,lifted,failed",
    "flax_consignment:ref:flax_consignment:r code:text:r field_name:text:r "
    "windrow_count:count dew_retted_grams:grams retting_cents:cents lifted_on:date",
    transitions="spread>dew_retted spread>failed dew_retted>turned turned>lifted dew_retted>failed",
)
FLAX_FINENESS_ASSAY = declare(
    "flax_fineness_assay",
    "sampled,measured,passed,failed,remeasured",
    "flax_consignment:ref:flax_consignment:r code:text:r fibre_fineness_bp:bp shive_bp:bp "
    "sample_count:count fineness_cents:cents measured_on:date",
    transitions="sampled>measured measured>passed measured>failed failed>remeasured "
    "remeasured>passed remeasured>failed",
)
FLAX_HACKLING_RUN = declare(
    "flax_hackling_run",
    "queued,hackling,combed,bundled,failed",
    "flax_consignment:ref:flax_consignment:r code:text:r "
    "hackle_kind:enum:coarse|fine|dressed_line:r machine_count:count hackled_grams:grams "
    "hackling_cents:cents hackled_on:date",
    transitions="queued>hackling hackling>combed combed>bundled hackling>failed failed>queued",
)
FLAX_ORIGIN_DECLARATION = declare(
    "flax_origin_declaration",
    "drafted,declared,verified,rejected",
    "flax_consignment:ref:flax_consignment:r code:text:r "
    "provenance_kind:enum:origin|retting_method|fibre_content:r farm_count:count "
    "provenance_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
FLAX_WAREHOUSE_RECEIPT = declare(
    "flax_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "flax_consignment:ref:flax_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_flax_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
FLAX_BALE_PRESSING_ORDER = declare(
    "flax_bale_pressing_order",
    "requested,pressed,wrapped,despatched,cancelled",
    "flax_consignment:ref:flax_consignment:r code:text:r bale_count:count "
    "pressed_flax_grams:grams pressing_cents:cents ordered_on:date",
    transitions="requested>pressed requested>cancelled pressed>wrapped wrapped>despatched",
)
