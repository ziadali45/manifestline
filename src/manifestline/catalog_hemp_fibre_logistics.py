"""Catalogue declarations: hemp_fibre_logistics."""

from manifestline.declarations import declare

HEMP_CONSIGNMENT = declare(
    "hemp_consignment",
    "contracted,decorticated,shipped,delivered,cancelled",
    "reference:text:r cultivar_kind:enum:futura_75|finola|santhica|kompolti:r "
    "output_kind:enum:bast_fibre|hurd|hempcrete_binder|insulation_batt:r bale_count:count "
    "freight_cents:cents ship_on:date",
    transitions="contracted>decorticated contracted>cancelled decorticated>shipped "
    "shipped>delivered",
)
HEMP_STALK_LOT = declare(
    "hemp_stalk_lot",
    "received,dried,decorticated,rejected",
    "hemp_consignment:ref:hemp_consignment:r code:text:r grower_name:text:r "
    "bale_count:count stalk_grams:grams stalk_cents:cents received_on:date",
    transitions="received>dried received>rejected dried>decorticated decorticated>rejected",
)
HEMP_DECORTICATION_BATCH = declare(
    "hemp_decortication_batch",
    "queued,feeding,separated,cleaned,failed",
    "hemp_consignment:ref:hemp_consignment:r code:text:r decorticator_name:text:r "
    "shift_count:count separated_grams:grams decortication_cents:cents separated_on:date",
    transitions="queued>feeding feeding>separated separated>cleaned feeding>failed failed>queued",
)
HEMP_THC_ASSAY = declare(
    "hemp_thc_assay",
    "sampled,extracted,passed,failed,retested",
    "hemp_consignment:ref:hemp_consignment:r code:text:r thc_bp:bp cbd_bp:bp "
    "sample_count:count lab_cents:cents tested_on:date",
    transitions="sampled>extracted extracted>passed extracted>failed failed>retested "
    "retested>passed retested>failed",
)
HEMP_CARDING_RUN = declare(
    "hemp_carding_run",
    "queued,carding,webbed,needled,failed",
    "hemp_consignment:ref:hemp_consignment:r code:text:r "
    "batt_kind:enum:insulation|matting|nonwoven|acoustic:r carder_count:count "
    "carded_grams:grams carding_cents:cents carded_on:date",
    transitions="queued>carding carding>webbed webbed>needled carding>failed failed>queued",
)
HEMP_LICENCE_DECLARATION = declare(
    "hemp_licence_declaration",
    "drafted,declared,verified,rejected",
    "hemp_consignment:ref:hemp_consignment:r code:text:r "
    "licence_kind:enum:cultivation|thc_compliance|origin|seed_certified:r field_count:count "
    "licence_cents:cents declared_on:date",
    transitions="drafted>declared declared>verified declared>rejected",
)
HEMP_WAREHOUSE_RECEIPT = declare(
    "hemp_warehouse_receipt",
    "expected,received,stored,released,damaged",
    "hemp_consignment:ref:hemp_consignment:r code:text:r warehouse_name:text:r "
    "bale_count:count stored_hemp_grams:grams storage_cents:cents received_on:date",
    transitions="expected>received received>stored stored>released received>damaged damaged>stored",
)
HEMP_BALE_WRAPPING_ORDER = declare(
    "hemp_bale_wrapping_order",
    "requested,wrapped,strapped,despatched,cancelled",
    "hemp_consignment:ref:hemp_consignment:r code:text:r bale_count:count "
    "wrapped_hemp_grams:grams wrapping_cents:cents ordered_on:date",
    transitions="requested>wrapped requested>cancelled wrapped>strapped strapped>despatched",
)
